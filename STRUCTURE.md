# Repository Structure

```
📁 epub/
├── 📄 README.md                           # Main documentation
├── 📄 .gitignore                          # Git ignore rules
│
├── 📖 SagradaBibliaStraubinger.epub       # ✨ OPTIMIZED VERSION (Download this!)
├── 📖 SagradaBibliaStraubinger_original.epub  # Original version (for reference)
│
└── 🛠️ Scripts/
    ├── split_footnotes.py                 # Main splitting script
    ├── update_content_opf.py              # Updates EPUB manifest
    ├── repack_epub.py                     # Repacks the EPUB
    └── validate_epub.py                   # Validates EPUB structure
```

## Quick Start

1. **Just want the book?**  
   → Download `SagradaBibliaStraubinger.epub`

2. **Want to reproduce the optimization?**  
   → See instructions in `README.md`

3. **Want to apply this to another EPUB?**  
   → Modify `split_footnotes.py` for your needs
