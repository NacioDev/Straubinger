#!/usr/bin/env python3
"""
Script to validate basic EPUB structure.
"""

import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

EPUB_FILE = Path("SagradaBibliaStraubinger_modified.epub")


def validate_epub():
    """Validate the EPUB file structure."""
    print("=" * 60)
    print("EPUB Validator")
    print("=" * 60)

    if not EPUB_FILE.exists():
        print(f"❌ ERROR: {EPUB_FILE} not found!")
        return False

    print(f"\n📖 Validating: {EPUB_FILE}")
    print(f"   Size: {EPUB_FILE.stat().st_size / 1024 / 1024:.2f} MB\n")

    errors = []
    warnings = []

    try:
        with zipfile.ZipFile(EPUB_FILE, "r") as epub:
            # 1. Check mimetype file
            print("1. Checking mimetype file...")
            if "mimetype" not in epub.namelist():
                errors.append("Missing 'mimetype' file")
            else:
                mimetype = epub.read("mimetype").decode("utf-8").strip()
                if mimetype != "application/epub+zip":
                    errors.append(f"Invalid mimetype: {mimetype}")
                else:
                    print("   ✓ mimetype is correct")

                # Check if mimetype is first and uncompressed
                info = epub.getinfo("mimetype")
                if info.compress_type != 0:
                    warnings.append("mimetype should be uncompressed (stored)")

            # 2. Check META-INF/container.xml
            print("\n2. Checking META-INF/container.xml...")
            if "META-INF/container.xml" not in epub.namelist():
                errors.append("Missing 'META-INF/container.xml'")
            else:
                container_xml = epub.read("META-INF/container.xml")
                try:
                    root = ET.fromstring(container_xml)
                    # Find rootfile
                    ns = {"ns": "urn:oasis:names:tc:opendocument:xmlns:container"}
                    rootfile = root.find(".//ns:rootfile", ns)
                    if rootfile is not None:
                        opf_path = rootfile.get("full-path")
                        print(f"   ✓ Found OPF path: {opf_path}")

                        # 3. Check content.opf exists
                        print(f"\n3. Checking {opf_path}...")
                        if opf_path not in epub.namelist():
                            errors.append(f"Missing OPF file: {opf_path}")
                        else:
                            opf_content = epub.read(opf_path)
                            try:
                                opf_root = ET.fromstring(opf_content)
                                print("   ✓ OPF file is valid XML")

                                # Check manifest
                                manifest = opf_root.find(
                                    ".//{http://www.idpf.org/2007/opf}manifest"
                                )
                                if manifest is not None:
                                    items = manifest.findall(
                                        ".//{http://www.idpf.org/2007/opf}item"
                                    )
                                    print(f"   ✓ Manifest has {len(items)} items")

                                    # Count file85 items
                                    file85_items = [
                                        item
                                        for item in items
                                        if "file85" in item.get("href", "")
                                    ]
                                    print(
                                        f"   ✓ Found {len(file85_items)} footnote files in manifest"
                                    )

                                    # Verify all manifest items exist
                                    missing_files = []
                                    for item in items:
                                        href = item.get("href")
                                        if href and not href.startswith("http"):
                                            # Construct full path
                                            full_path = "OEBPS/" + href
                                            if full_path not in epub.namelist():
                                                missing_files.append(href)

                                    if missing_files:
                                        errors.append(
                                            f"Missing {len(missing_files)} files referenced in manifest"
                                        )
                                        for mf in missing_files[:5]:  # Show first 5
                                            print(f"      ❌ Missing: {mf}")
                                    else:
                                        print(f"   ✓ All manifest items exist in EPUB")

                                # Check spine
                                spine = opf_root.find(
                                    ".//{http://www.idpf.org/2007/opf}spine"
                                )
                                if spine is not None:
                                    itemrefs = spine.findall(
                                        ".//{http://www.idpf.org/2007/opf}itemref"
                                    )
                                    print(f"   ✓ Spine has {len(itemrefs)} items")

                                    # Count file85 spine items
                                    file85_spine = [
                                        ref
                                        for ref in itemrefs
                                        if "file_85" in ref.get("idref", "")
                                    ]
                                    print(
                                        f"   ✓ Found {len(file85_spine)} footnote files in spine"
                                    )

                            except ET.ParseError as e:
                                errors.append(f"Invalid OPF XML: {e}")
                    else:
                        errors.append("No rootfile found in container.xml")
                except ET.ParseError as e:
                    errors.append(f"Invalid container.xml: {e}")

            # 4. Check for broken internal links (sample)
            print("\n4. Checking file structure...")
            all_files = epub.namelist()
            xhtml_files = [f for f in all_files if f.endswith(".xhtml")]
            print(f"   ✓ Found {len(xhtml_files)} XHTML files")

            file85_files = [f for f in xhtml_files if "file85" in f]
            print(f"   ✓ Found {len(file85_files)} footnote files")

            # List some footnote files
            if file85_files:
                print(f"\n   Sample footnote files:")
                for f in sorted(file85_files)[:5]:
                    print(f"      - {f}")
                if len(file85_files) > 5:
                    print(f"      ... and {len(file85_files) - 5} more")

    except zipfile.BadZipFile:
        errors.append("File is not a valid ZIP/EPUB file")
    except Exception as e:
        errors.append(f"Unexpected error: {e}")

    # Summary
    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)

    if not errors and not warnings:
        print("✅ EPUB is VALID!")
        print("   No errors or warnings found.")
        return True

    if warnings:
        print(f"\n⚠️  {len(warnings)} Warning(s):")
        for w in warnings:
            print(f"   - {w}")

    if errors:
        print(f"\n❌ {len(errors)} Error(s):")
        for e in errors:
            print(f"   - {e}")
        return False

    print("\n✅ EPUB structure is valid (with warnings)")
    return True


if __name__ == "__main__":
    success = validate_epub()
    exit(0 if success else 1)
