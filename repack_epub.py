#!/usr/bin/env python3
"""
Script to repack the extracted EPUB back into a single .epub file.
"""

import os
import zipfile
from pathlib import Path

# Configuration
EXTRACTED_DIR = Path("SagradaBibliaStraubinger_extracted")
OUTPUT_EPUB = Path("SagradaBibliaStraubinger_modified.epub")


def create_epub():
    """Create an EPUB file from the extracted directory."""
    print("=" * 60)
    print("EPUB Repacker")
    print("=" * 60)

    if not EXTRACTED_DIR.exists():
        print(f"Error: {EXTRACTED_DIR} not found!")
        return

    print(f"\nRepacking {EXTRACTED_DIR} into {OUTPUT_EPUB}...")

    # Remove old output file if it exists
    if OUTPUT_EPUB.exists():
        OUTPUT_EPUB.unlink()
        print(f"  Removed existing {OUTPUT_EPUB}")

    with zipfile.ZipFile(OUTPUT_EPUB, "w", zipfile.ZIP_DEFLATED) as epub:
        # The mimetype file MUST be the first file and MUST be uncompressed
        mimetype_path = EXTRACTED_DIR / "mimetype"
        if mimetype_path.exists():
            print("  Adding mimetype (uncompressed)...")
            epub.write(mimetype_path, "mimetype", compress_type=zipfile.ZIP_STORED)

        # Add all other files
        print("  Adding other files...")
        file_count = 0

        for root, dirs, files in os.walk(EXTRACTED_DIR):
            for file in files:
                if file == "mimetype":
                    continue  # Already added

                file_path = Path(root) / file
                arcname = file_path.relative_to(EXTRACTED_DIR)

                epub.write(file_path, arcname, compress_type=zipfile.ZIP_DEFLATED)
                file_count += 1

                if file_count % 10 == 0:
                    print(f"    Added {file_count} files...")

        print(f"  Total files added: {file_count + 1}")  # +1 for mimetype

    print("\n" + "=" * 60)
    print("COMPLETE!")
    print("=" * 60)
    print(f"Created: {OUTPUT_EPUB}")
    print(f"Size: {OUTPUT_EPUB.stat().st_size / 1024 / 1024:.2f} MB")
    print("\nYou can now test this EPUB in your e-reader!")


if __name__ == "__main__":
    create_epub()
