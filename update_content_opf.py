#!/usr/bin/env python3
"""
Script to update content.opf with the new footnote files.
"""

from pathlib import Path

# Configuration
OEBPS_DIR = Path("SagradaBibliaStraubinger_extracted/OEBPS")
CONTENT_OPF = OEBPS_DIR / "content.opf"


def update_content_opf():
    """Update content.opf to include the new footnote files."""
    print("Updating content.opf...")

    with open(CONTENT_OPF, "r", encoding="utf-8") as f:
        content = f.read()

    # Find all file85_*.xhtml files
    footnote_files = sorted(OEBPS_DIR.glob("file85_*.xhtml"))
    print(f"Found {len(footnote_files)} new footnote files to add")

    # Generate manifest items
    manifest_items = []
    spine_items = []

    for file_path in footnote_files:
        filename = file_path.name
        file_id = filename.replace(".xhtml", "").replace("file85_", "output_file_85_")

        manifest_item = f'<item href="{filename}" id="{file_id}" media-type="application/xhtml+xml"/>'
        spine_item = f'<itemref idref="{file_id}"/>'

        manifest_items.append(manifest_item)
        spine_items.append(spine_item)

    # Insert manifest items after file85.xhtml
    manifest_insert_point = '<item href="file85.xhtml" id="output_file_85" media-type="application/xhtml+xml"/>'

    if manifest_insert_point in content:
        # Add all new manifest items
        new_manifest = manifest_insert_point + "\n" + "\n".join(manifest_items)
        content = content.replace(manifest_insert_point, new_manifest)
        print(f"  Added {len(manifest_items)} items to manifest")
    else:
        print("  ERROR: Could not find insertion point in manifest")
        return False

    # Insert spine items after file85
    spine_insert_point = '<itemref idref="output_file_85"/>'

    if spine_insert_point in content:
        # Add all new spine items
        new_spine = spine_insert_point + "\n" + "\n".join(spine_items)
        content = content.replace(spine_insert_point, new_spine)
        print(f"  Added {len(spine_items)} items to spine")
    else:
        print("  ERROR: Could not find insertion point in spine")
        return False

    # Write updated content.opf
    with open(CONTENT_OPF, "w", encoding="utf-8") as f:
        f.write(content)

    print("  ✓ content.opf updated successfully")
    return True


if __name__ == "__main__":
    print("=" * 60)
    print("Content.opf Updater")
    print("=" * 60)
    update_content_opf()
    print("=" * 60)
    print("COMPLETE!")
    print("=" * 60)
