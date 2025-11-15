# Databento Python Library - Documentation

This directory contains comprehensive auto-generated documentation for the databento-python repository.

## Structure

The documentation is organized in a mirrored tree structure:

- Each source folder has a corresponding docs folder
- Each source file has `_docs.md` and `_kw.md` files
- Each folder has `index.md`, `doc.md`, and `sub.md`

## Main Files

- **index.md** - Main entry point and navigation
- **keywords.md** - Global A-Z keyword index
- **comprehensive_book.md** - Complete documentation in book form
- **manifest.json** - Metadata and checksums
- **verification_report.md** - Quality checks

## How to Use

1. Start with [index.md](./index.md) for navigation
2. Use [keywords.md](./keywords.md) to search for specific terms
3. Read [comprehensive_book.md](./comprehensive_book.md) for a complete overview

## Regeneration

To regenerate this documentation:

```bash
# Run the complete generator
python3 repo_book_generator.py
python3 file_processor.py
python3 folder_processor.py
python3 global_merger.py
```

## Resumability

The generation process is idempotent and resumable:
- Progress is tracked in `.progress.log`
- Re-running will skip already processed files
- Use `--force` flag to regenerate everything

**Last Generated**: 2025-11-15 12:56:28
**Generator Version**: 1.0.0
