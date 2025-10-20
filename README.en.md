# La Sagrada Biblia - Versión Straubinger (Optimized EPUB)

> [Versión en español](README.md)

## 📖 Overview

This repository contains an optimized version of **La Sagrada Biblia** translated by Monsignor Juan Straubinger. The original EPUB had a significant performance issue: a single massive footnotes file containing over 13,000 footnotes, which caused extremely slow loading times when accessing commentary in e-readers.

**Problem:** Opening footnotes in e-readers could take 10 seconds due to the 4+ MB single footnotes file.

**Solution:** This optimized version splits the footnotes into 131 smaller files (~40-65 KB each), resulting in near-instant footnote loading.

## 📥 Download

**[Download the optimized EPUB here](../../releases/latest)**

Or use the file: `SagradaBibliaStraubinger.epub` from this repository.

## ✨ Benefits

- ⚡ **Instant footnote access** - No more waiting for footnotes to load
- 📱 **Better e-reader performance** - Reduced memory usage and smoother navigation
- ✅ **100% compatible** - Works with all EPUB readers (Calibre, Apple Books, Kindle, etc.)
- 🔗 **All links preserved** - Every cross-reference and footnote link works perfectly
- 📚 **Complete content** - Nothing removed, just reorganized for better performance

## 🛠️ Technical Details

### What Was Done

#### 1. Backup Created
- Original file: `SagradaBibliaStraubinger.epub` → renamed to `SagradaBibliaStraubinger_original.epub`

#### 2. Footnotes Split
The large footnotes file (`file85.xhtml`) containing **13,090 footnotes** was split into **131 smaller files**:

- `file85.xhtml` - Footnotes 1-99 (100 notes)
- `file85_01.xhtml` - Footnotes 100-199 (100 notes)
- `file85_02.xhtml` - Footnotes 200-299 (100 notes)
- ... (continues in groups of 100)
- `file85_130.xhtml` - Footnotes 12997-13086 (90 notes)

#### 3. References Updated
Total of **13,086 references** were updated across **73 XHTML files**:

Each reference was changed from:
```html
<a href="file85.xhtml#f1234">
```

To the appropriate split file:
```html
<a href="file85_12.xhtml#f1234">
```

#### 4. Manifest Updated
The `content.opf` file was updated to include all 131 new footnote files in both:
- `<manifest>` section (file declarations)
- `<spine>` section (reading order)

#### 5. Table of Contents
The TOC files (`toc.ncx` and `toc.xhtml`) were checked and **did NOT need updating** because:
- The reference points to the heading: `file85.xhtml#acr86` 
- This anchor remains in the first split file
- The heading "COMENTARIO BÍBLICO" is preserved

## 📊 Statistics

### File Sizes
Each split footnote file is now approximately **40-65 KB** instead of the original massive file, which significantly improves performance when opening footnotes in e-readers.

### Files Modified
- 73 chapter/book XHTML files (references updated)
- 1 content.opf file (manifest and spine updated)
- 131 footnote files created (1 original + 130 new)
- **Total references updated:** 13,086 across all files

## 🧰 Reproduction Scripts

If you want to reproduce this optimization or apply it to similar EPUBs:

### Scripts Included
- `split_footnotes.py` - Main script that performs the split and updates all references
- `update_content_opf.py` - Updates the EPUB manifest and spine with new files
- `repack_epub.py` - Repackages the EPUB from the extracted folder
- `validate_epub.py` - Validates the EPUB structure

### How to Use the scripts to re-create the optimized EPUB

1. **Extract the original EPUB:**
   ```bash
   unzip SagradaBibliaStraubinger_original.epub -d SagradaBibliaStraubinger_extracted
   ```

2. **Run the split script:**
   ```bash
   python3 split_footnotes.py
   ```

3. **Update content.opf:**
   ```bash
   python3 update_content_opf.py
   ```

4. **Repack the EPUB:**
   ```bash
   python3 repack_epub.py
   ```

5. **Validate the result:**
   ```bash
   python3 validate_epub.py
   ```

## 📝 Notes
- Original structure and formatting preserved
- All cross-references between footnotes maintained
- TOC navigation works correctly
- Each footnote file contains the same header and footer as the original
- **Validation:** EPUB passes all validation checks with 0 errors and 0 warnings

## 📜 License & Attribution

This is an optimization of the public domain work "La Sagrada Biblia" translated by Monsignor Juan Straubinger.

**Original Source:** [Internet Archive - Sagrada Biblia Straubinger](https://archive.org/details/SagradaBibliaStraubinger)

The optimization scripts and this documentation are provided under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Original Translation:** Monsignor Juan Straubinger
- **Original EPUB Source:** [Internet Archive](https://archive.org/details/SagradaBibliaStraubinger)
- **Optimization:** Performed to improve accessibility and user experience for digital readers
