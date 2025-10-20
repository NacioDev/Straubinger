#!/usr/bin/env python3
"""
Script to split file85.xhtml (footnotes file) into multiple smaller files
and update all references across the EPUB.
"""

import re
import os
from pathlib import Path
from bs4 import BeautifulSoup

# Configuration
EXTRACTED_DIR = Path("SagradaBibliaStraubinger_extracted")
OEBPS_DIR = EXTRACTED_DIR / "OEBPS"
FOOTNOTES_FILE = OEBPS_DIR / "file85.xhtml"
NOTES_PER_FILE = 100


def parse_footnotes_file():
    """Parse file85.xhtml and extract all footnotes."""
    print(f"Reading {FOOTNOTES_FILE}...")

    with open(FOOTNOTES_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    soup = BeautifulSoup(content, "xml")

    # Extract header, body opening, and footer
    html_tag = soup.find("html")
    head = soup.find("head")
    body = soup.find("body")

    # Get all footnote paragraphs (p tags with class="ftn")
    footnotes = body.find_all("p", class_="ftn")

    print(f"Found {len(footnotes)} footnotes")

    # Extract the heading and separator at the end
    heading = body.find("h4", class_="Secciones")
    separator_div = body.find("div", class_="separator")

    return {
        "html_attrs": html_tag.attrs if html_tag else {},
        "head": str(head) if head else "",
        "heading": str(heading) if heading else "",
        "footnotes": [str(fn) for fn in footnotes],
        "separator": str(separator_div) if separator_div else "",
    }


def create_footnote_files(data):
    """Create multiple footnote files, each containing NOTES_PER_FILE footnotes."""
    footnotes = data["footnotes"]
    total_files = (len(footnotes) + NOTES_PER_FILE - 1) // NOTES_PER_FILE

    print(f"\nCreating {total_files} footnote files...")

    created_files = []

    for file_idx in range(total_files):
        start_idx = file_idx * NOTES_PER_FILE
        end_idx = min(start_idx + NOTES_PER_FILE, len(footnotes))

        file_footnotes = footnotes[start_idx:end_idx]

        # Determine filename
        if file_idx == 0:
            # Keep the first file as file85.xhtml
            filename = "file85.xhtml"
        else:
            # Create new files: file85_01.xhtml, file85_02.xhtml, etc.
            filename = f"file85_{file_idx:02d}.xhtml"

        filepath = OEBPS_DIR / filename

        # Extract footnote range from the actual IDs
        first_id = extract_footnote_id(file_footnotes[0])
        last_id = extract_footnote_id(file_footnotes[-1])

        print(
            f"  Creating {filename} with footnotes {first_id}-{last_id} ({len(file_footnotes)} notes)"
        )

        # Build the complete HTML file
        html_attrs_str = " ".join([f'{k}="{v}"' for k, v in data["html_attrs"].items()])

        html_content = f"""<?xml version="1.0" encoding="UTF-8" ?><!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">
<html {html_attrs_str}>
 {data['head']}
 <body>
  {data['heading']}"""

        # Add footnotes
        for footnote in file_footnotes:
            html_content += f"\n  {footnote}"

        # Add separator at the end
        html_content += f"""
  {data['separator']}
 </body>
</html>"""

        # Write file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)

        created_files.append(
            {
                "filename": filename,
                "start_id": first_id,
                "end_id": last_id,
            }
        )

    return created_files


def extract_footnote_id(footnote_html):
    """Extract the footnote ID from the HTML string."""
    match = re.search(r'id="f(\d+)"', footnote_html)
    if match:
        return int(match.group(1))
    return None


def build_footnote_mapping(created_files):
    """Build a mapping from footnote ID to filename."""
    mapping = {}

    for file_info in created_files:
        filename = file_info["filename"]
        start_id = file_info["start_id"]
        end_id = file_info["end_id"]

        for footnote_id in range(start_id, end_id + 1):
            mapping[footnote_id] = filename

    return mapping


def update_references_in_files(footnote_mapping):
    """Update all references to file85.xhtml in other XHTML files."""
    print("\nUpdating references in all XHTML files...")

    # Get all XHTML files except the footnote files
    xhtml_files = list(OEBPS_DIR.glob("file*.xhtml"))
    footnote_files = list(OEBPS_DIR.glob("file85*.xhtml"))
    files_to_update = [f for f in xhtml_files if f not in footnote_files]

    total_replacements = 0

    for filepath in files_to_update:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        original_content = content

        # Find all references to file85.xhtml#f[number]
        # Pattern: href="file85.xhtml#f12394"
        def replace_reference(match):
            footnote_id = int(match.group(1))
            if footnote_id in footnote_mapping:
                new_filename = footnote_mapping[footnote_id]
                return f'href="{new_filename}#f{footnote_id}"'
            return match.group(0)  # Keep original if not found

        content = re.sub(r'href="file85\.xhtml#f(\d+)"', replace_reference, content)

        if content != original_content:
            replacements = len(
                re.findall(r'href="file85\.xhtml#f\d+"', original_content)
            )
            total_replacements += replacements
            print(f"  Updated {filepath.name}: {replacements} references")

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

    print(f"\nTotal references updated: {total_replacements}")


def update_content_opf(created_files):
    """Update content.opf to include the new footnote files."""
    content_opf = OEBPS_DIR / "content.opf"

    print(f"\nUpdating {content_opf}...")

    with open(content_opf, "r", encoding="utf-8") as f:
        content = f.read()

    soup = BeautifulSoup(content, "xml")
    manifest = soup.find("manifest")
    spine = soup.find("spine")

    # Find the existing file85 item in manifest
    file85_item = manifest.find("item", {"id": "file85"})

    if file85_item:
        # Get the position to insert new items
        file85_position = list(manifest.children).index(file85_item)

        # Add new manifest items for each new file (skip file85.xhtml as it already exists)
        for file_info in created_files[1:]:  # Skip first file (file85.xhtml)
            filename = file_info["filename"]
            file_id = filename.replace(".xhtml", "")

            new_item = soup.new_tag(
                "item",
                href=filename,
                id=file_id,
                **{"media-type": "application/xhtml+xml"},
            )

            # Insert after file85
            file85_item.insert_after(new_item)
            file85_item = new_item

    # Add itemrefs to spine
    if spine:
        file85_itemref = spine.find("itemref", {"idref": "file85"})

        if file85_itemref:
            # Add new itemrefs for each new file
            for file_info in created_files[1:]:  # Skip first file
                filename = file_info["filename"]
                file_id = filename.replace(".xhtml", "")

                new_itemref = soup.new_tag("itemref", idref=file_id)
                file85_itemref.insert_after(new_itemref)
                file85_itemref = new_itemref

    # Write updated content.opf
    with open(content_opf, "w", encoding="utf-8") as f:
        f.write(str(soup))

    print(f"  Added {len(created_files) - 1} new entries to manifest and spine")


def main():
    """Main function to orchestrate the split and update process."""
    print("=" * 60)
    print("EPUB Footnotes Splitter")
    print("=" * 60)

    # Check if files exist
    if not FOOTNOTES_FILE.exists():
        print(f"Error: {FOOTNOTES_FILE} not found!")
        return

    # Step 1: Parse the footnotes file
    data = parse_footnotes_file()

    # Step 2: Create multiple footnote files
    created_files = create_footnote_files(data)

    # Step 3: Build footnote ID to filename mapping
    footnote_mapping = build_footnote_mapping(created_files)

    # Step 4: Update references in all other files
    update_references_in_files(footnote_mapping)

    # Step 5: Update content.opf
    update_content_opf(created_files)

    print("\n" + "=" * 60)
    print("COMPLETE!")
    print("=" * 60)
    print(f"Created {len(created_files)} footnote files")
    print(f"Each file contains up to {NOTES_PER_FILE} footnotes")
    print("\nNext steps:")
    print("1. Review the split files to ensure everything looks correct")
    print("2. Test the EPUB by repacking it (use the command below)")
    print("3. Open in your e-reader to verify functionality")


if __name__ == "__main__":
    main()
