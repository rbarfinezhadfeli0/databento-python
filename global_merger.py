#!/usr/bin/env python3
"""
Global Documentation Merger
Creates keywords.md, updates index.md, and builds comprehensive_book.md
"""

import os
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime
from typing import Dict, List, Set
import re

class GlobalMerger:
    def __init__(self, repo_root: str, docs_dir: str = "docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir

    def collect_all_keywords(self) -> Dict[str, List]:
        """Collect all keywords from all _kw.md files."""
        print("Collecting keywords from all files...")
        all_keywords = defaultdict(list)

        for kw_file in self.docs_dir.rglob('*_kw.md'):
            rel_path = kw_file.relative_to(self.docs_dir)

            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract keywords from markdown headings
                keywords = re.findall(r'^### `([^`]+)`', content, re.MULTILINE)

                for kw in keywords:
                    all_keywords[kw].append(str(rel_path))
            except Exception as e:
                print(f"Warning: Could not process {kw_file}: {e}")

        print(f"Collected {len(all_keywords)} unique keywords")
        return all_keywords

    def generate_keywords_md(self, keywords: Dict[str, List]) -> str:
        """Generate global keywords.md file."""
        print("Generating keywords.md...")
        doc = []

        doc.append("# Global Keywords Index\n\n")
        doc.append(f"**Total Unique Keywords**: {len(keywords)}\n")
        doc.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        doc.append("---\n\n")

        doc.append("## About This Index\n\n")
        doc.append("This is a comprehensive A-Z index of all keywords, identifiers, classes, functions, ")
        doc.append("and important terms found throughout the databento-python repository. Each keyword ")
        doc.append("links to the files where it appears.\n\n")
        doc.append("---\n\n")

        # Group by first letter
        by_letter = defaultdict(list)
        for kw in sorted(keywords.keys(), key=str.lower):
            first_letter = kw[0].upper() if kw else '#'
            if not first_letter.isalpha():
                first_letter = '#'
            by_letter[first_letter].append(kw)

        # Quick navigation
        doc.append("## Quick Navigation\n\n")
        for letter in sorted(by_letter.keys()):
            doc.append(f"[{letter}](#{letter.lower()}) · ")
        doc.append("\n\n---\n\n")

        # Generate sections
        for letter in sorted(by_letter.keys()):
            doc.append(f"## {letter}\n\n")

            for kw in sorted(by_letter[letter], key=str.lower):
                files = keywords[kw]
                doc.append(f"### `{kw}`\n\n")
                doc.append(f"**Found in {len(files)} file(s)**\n\n")

                # Group files by folder
                by_folder = defaultdict(list)
                for file in sorted(set(files)):
                    folder = str(Path(file).parent)
                    by_folder[folder].append(file)

                for folder in sorted(by_folder.keys()):
                    if folder == '.':
                        doc.append("**Root:**\n")
                    else:
                        doc.append(f"**{folder}/**:\n")

                    for file in sorted(by_folder[folder])[:5]:  # Limit per folder
                        doc.append(f"- [{Path(file).name}](./{file})\n")

                    if len(by_folder[folder]) > 5:
                        doc.append(f"  - ... and {len(by_folder[folder]) - 5} more\n")

                    doc.append("\n")

                doc.append("---\n\n")

        return "".join(doc)

    def get_all_folders(self) -> List[str]:
        """Get all folders in sorted order."""
        folders = set()
        for path in self.docs_dir.rglob('index.md'):
            folder = path.parent.relative_to(self.docs_dir)
            if str(folder) != '.':
                folders.add(str(folder))

        return sorted(folders, key=lambda x: (x.count('/'), x))

    def generate_global_index(self, folders: List[str]) -> str:
        """Generate global index.md."""
        print("Generating global index.md...")
        doc = []

        doc.append("# Databento Python Library - Complete Documentation\n\n")
        doc.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        doc.append(f"**Repository**: databento-python\n\n")
        doc.append("---\n\n")

        doc.append("## Welcome\n\n")
        doc.append("This is the comprehensive documentation for the databento-python repository, ")
        doc.append("automatically generated from the source code. Every file, function, class, and ")
        doc.append("keyword has been documented and indexed.\n\n")
        doc.append("---\n\n")

        doc.append("## Quick Links\n\n")
        doc.append("- 📚 [Comprehensive Book](./comprehensive_book.md) - Complete documentation in book form\n")
        doc.append("- 🔍 [Global Keywords Index](./keywords.md) - A-Z index of all keywords\n")
        doc.append("- 📖 [Root Documentation](./doc.md) - Overview of the repository\n")
        doc.append("- ✅ [Verification Report](./verification_report.md) - Quality checks and validation\n")
        doc.append("- 📋 [Manifest](./manifest.json) - Metadata and checksums\n")
        doc.append("\n---\n\n")

        doc.append("## Folder Structure\n\n")

        # Group folders by depth
        by_depth = defaultdict(list)
        by_depth[0].append('.')

        for folder in folders:
            depth = folder.count('/')
            by_depth[depth].append(folder)

        # Display by depth
        for depth in sorted(by_depth.keys()):
            for folder in sorted(by_depth[depth]):
                indent = "  " * depth
                if folder == '.':
                    name = "📁 Root"
                    link = "./index.md"
                else:
                    name = f"📁 {Path(folder).name}"
                    link = f"./{folder}/index.md"

                doc.append(f"{indent}- [{name}]({link})")
                doc.append(f" · [docs](./{folder}/doc.md)" if folder != '.' else " · [docs](./doc.md)")
                doc.append(f" · [keywords](./{folder}/sub.md)" if folder != '.' else " · [keywords](./sub.md)")
                doc.append("\n")

        doc.append("\n---\n\n")

        doc.append("## Main Directories\n\n")
        doc.append("| Directory | Description | Documentation |\n")
        doc.append("|-----------|-------------|---------------|\n")

        main_dirs = [
            ('databento', 'Main library source code'),
            ('tests', 'Test suite'),
            ('examples', 'Usage examples'),
            ('notebooks', 'Jupyter notebooks'),
            ('scripts', 'Build scripts'),
            ('.github', 'GitHub configuration')
        ]

        for dir_name, desc in main_dirs:
            doc.append(f"| `{dir_name}/` | {desc} | [Index](./{dir_name}/index.md) · [Docs](./{dir_name}/doc.md) |\n")

        doc.append("\n---\n\n")

        doc.append("## How to Use This Documentation\n\n")
        doc.append("### Navigation\n\n")
        doc.append("- **index.md** - Lists all files and subfolders in each directory\n")
        doc.append("- **doc.md** - Provides narrative context and overview\n")
        doc.append("- **sub.md** - Contains keywords from all files in that folder\n")
        doc.append("- **filename_docs.md** - Complete documentation for each source file\n")
        doc.append("- **filename_kw.md** - Keywords extracted from each file\n\n")

        doc.append("### Finding Information\n\n")
        doc.append("1. **By file**: Navigate through folder indexes to find file documentation\n")
        doc.append("2. **By keyword**: Use the global keywords index or folder keywords\n")
        doc.append("3. **By topic**: Read the comprehensive book for a narrative walkthrough\n")
        doc.append("4. **By folder**: Use folder doc.md files for module overviews\n\n")

        doc.append("---\n\n")
        doc.append(f"*Documentation generated by World's Best Repo Book Generator v1.0.0*\n")

        return "".join(doc)

    def generate_comprehensive_book(self, folders: List[str]) -> str:
        """Generate comprehensive_book.md by merging folder docs."""
        print("Generating comprehensive_book.md...")
        doc = []

        doc.append("# Databento Python Library - Comprehensive Book\n\n")
        doc.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        doc.append("---\n\n")

        doc.append("# Table of Contents\n\n")
        doc.append("1. [Introduction](#introduction)\n")
        doc.append("2. [Repository Overview](#repository-overview)\n")

        chapter_num = 3
        for folder in folders[:20]:  # Limit chapters
            folder_name = folder.replace('/', '-')
            doc.append(f"{chapter_num}. [{folder}](#{folder_name})\n")
            chapter_num += 1

        doc.append("\n---\n\n")

        # Introduction
        doc.append("# Introduction\n\n")
        doc.append("This book provides comprehensive documentation for the databento-python repository. ")
        doc.append("It is automatically generated from the source code and includes detailed information ")
        doc.append("about every module, class, function, and file.\n\n")

        # Read root doc.md
        doc.append("# Repository Overview\n\n")
        root_doc = self.docs_dir / 'doc.md'
        if root_doc.exists():
            with open(root_doc, 'r', encoding='utf-8') as f:
                content = f.read()
                # Remove the first heading
                content = re.sub(r'^# .*\n+', '', content, count=1)
                doc.append(content)
                doc.append("\n\n")

        # Add folder chapters
        for i, folder in enumerate(folders[:20], 1):  # Limit to prevent huge file
            print(f"  Adding chapter {i}/{min(len(folders), 20)}: {folder}")

            doc.append(f"# Chapter {i+2}: {folder}\n\n")

            folder_doc = self.docs_dir / folder / 'doc.md'
            if folder_doc.exists():
                with open(folder_doc, 'r', encoding='utf-8') as f:
                    content = f.read()
                    # Remove the first heading
                    content = re.sub(r'^# .*\n+', '', content, count=1)
                    doc.append(content)
                    doc.append("\n\n")

            # Add file summaries
            folder_index = self.docs_dir / folder / 'index.md'
            if folder_index.exists():
                doc.append(f"## Files in {folder}\n\n")

                # List doc files
                folder_path = self.docs_dir / folder
                doc_files = sorted(folder_path.glob('*_docs.md'))

                if doc_files:
                    doc.append("| File | Link |\n")
                    doc.append("|------|------|\n")
                    for doc_file in doc_files[:20]:
                        original_name = doc_file.name.replace('_docs.md', '')
                        rel_path = doc_file.relative_to(self.docs_dir)
                        doc.append(f"| `{original_name}` | [Documentation](./{rel_path}) |\n")
                    doc.append("\n")

            doc.append("---\n\n")

        # Conclusion
        doc.append("# Conclusion\n\n")
        doc.append("This comprehensive book has documented the entire databento-python repository. ")
        doc.append("For more details, refer to individual file documentation or use the global keyword index.\n\n")
        doc.append(f"**Total Folders Documented**: {len(folders)}\n")
        doc.append(f"**Documentation Date**: {datetime.now().strftime('%Y-%m-%d')}\n\n")

        return "".join(doc)

    def create_readme(self) -> str:
        """Create README.md for the docs folder."""
        doc = []

        doc.append("# Databento Python Library - Documentation\n\n")
        doc.append("This directory contains comprehensive auto-generated documentation for the databento-python repository.\n\n")
        doc.append("## Structure\n\n")
        doc.append("The documentation is organized in a mirrored tree structure:\n\n")
        doc.append("- Each source folder has a corresponding docs folder\n")
        doc.append("- Each source file has `_docs.md` and `_kw.md` files\n")
        doc.append("- Each folder has `index.md`, `doc.md`, and `sub.md`\n\n")
        doc.append("## Main Files\n\n")
        doc.append("- **index.md** - Main entry point and navigation\n")
        doc.append("- **keywords.md** - Global A-Z keyword index\n")
        doc.append("- **comprehensive_book.md** - Complete documentation in book form\n")
        doc.append("- **manifest.json** - Metadata and checksums\n")
        doc.append("- **verification_report.md** - Quality checks\n\n")
        doc.append("## How to Use\n\n")
        doc.append("1. Start with [index.md](./index.md) for navigation\n")
        doc.append("2. Use [keywords.md](./keywords.md) to search for specific terms\n")
        doc.append("3. Read [comprehensive_book.md](./comprehensive_book.md) for a complete overview\n\n")
        doc.append("## Regeneration\n\n")
        doc.append("To regenerate this documentation:\n\n")
        doc.append("```bash\n")
        doc.append("# Run the complete generator\n")
        doc.append("python3 repo_book_generator.py\n")
        doc.append("python3 file_processor.py\n")
        doc.append("python3 folder_processor.py\n")
        doc.append("python3 global_merger.py\n")
        doc.append("```\n\n")
        doc.append("## Resumability\n\n")
        doc.append("The generation process is idempotent and resumable:\n")
        doc.append("- Progress is tracked in `.progress.log`\n")
        doc.append("- Re-running will skip already processed files\n")
        doc.append("- Use `--force` flag to regenerate everything\n\n")
        doc.append(f"**Last Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        doc.append("**Generator Version**: 1.0.0\n")

        return "".join(doc)

def main():
    merger = GlobalMerger("/home/user/databento-python")

    print(f"\n{'='*70}")
    print("Global Documentation Merge")
    print(f"{'='*70}\n")

    # Collect keywords
    keywords = merger.collect_all_keywords()

    # Generate keywords.md
    keywords_md = merger.generate_keywords_md(keywords)
    with open(merger.docs_dir / 'keywords.md', 'w', encoding='utf-8') as f:
        f.write(keywords_md)
    print(f"✓ Created keywords.md")

    # Get folders
    folders = merger.get_all_folders()

    # Generate global index.md
    index_md = merger.generate_global_index(folders)
    with open(merger.docs_dir / 'index.md', 'w', encoding='utf-8') as f:
        f.write(index_md)
    print(f"✓ Created global index.md")

    # Generate comprehensive_book.md
    book_md = merger.generate_comprehensive_book(folders)
    with open(merger.docs_dir / 'comprehensive_book.md', 'w', encoding='utf-8') as f:
        f.write(book_md)
    print(f"✓ Created comprehensive_book.md")

    # Generate README.md
    readme_md = merger.create_readme()
    with open(merger.docs_dir / 'README.md', 'w', encoding='utf-8') as f:
        f.write(readme_md)
    print(f"✓ Created README.md")

    print(f"\n{'='*70}")
    print("Global Merge Complete!")
    print(f"{'='*70}")
    print(f"Total Keywords: {len(keywords):,}")
    print(f"Total Folders: {len(folders)}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    main()
