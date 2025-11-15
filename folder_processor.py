#!/usr/bin/env python3
"""
Folder Documentation Processor
Generates index.md, doc.md, and sub.md for each folder in the repository.
"""

import os
import json
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set
import re

class FolderDocProcessor:
    def __init__(self, repo_root: str, docs_dir: str = "docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.folders_processed = 0

    def get_all_folders(self) -> Set[str]:
        """Get all unique folders from the docs directory."""
        folders = set()
        for path in self.docs_dir.rglob('*'):
            if path.is_dir() and path.name not in {'.', '..', '__pycache__'}:
                rel_path = path.relative_to(self.docs_dir)
                if str(rel_path) != '.':
                    folders.add(str(rel_path))

        # Also add the root
        folders.add('.')

        return folders

    def get_folder_contents(self, folder_path: str) -> Dict:
        """Get files and subfolders in a folder."""
        if folder_path == '.':
            docs_folder = self.docs_dir
        else:
            docs_folder = self.docs_dir / folder_path

        contents = {
            'files': [],
            'subfolders': [],
            'doc_files': [],
            'kw_files': []
        }

        if not docs_folder.exists():
            return contents

        # Get immediate children only
        for item in sorted(docs_folder.iterdir()):
            if item.is_dir():
                contents['subfolders'].append(item.name)
            elif item.is_file():
                if item.name.endswith('_docs.md'):
                    contents['doc_files'].append(item.name)
                elif item.name.endswith('_kw.md'):
                    contents['kw_files'].append(item.name)
                elif item.name not in {'index.md', 'doc.md', 'sub.md', '.progress.log', 'manifest.json'}:
                    contents['files'].append(item.name)

        return contents

    def get_original_files_in_folder(self, folder_path: str) -> List[str]:
        """Get original source files that correspond to this docs folder."""
        if folder_path == '.':
            source_folder = self.repo_root
        else:
            source_folder = self.repo_root / folder_path

        files = []
        if source_folder.exists() and source_folder.is_dir():
            for item in sorted(source_folder.iterdir()):
                if item.is_file() and not item.name.startswith('.'):
                    files.append(item.name)

        return files

    def extract_folder_purpose(self, folder_path: str) -> str:
        """Determine the purpose of a folder based on its path and contents."""
        folder_name = Path(folder_path).name if folder_path != '.' else 'root'

        # Special folders
        if folder_path == '.':
            return "Root directory containing the main databento-python repository documentation."
        elif folder_path == 'databento':
            return "Main source code package for the databento Python library."
        elif folder_path == 'tests':
            return "Test suite containing unit tests and integration tests for the databento library."
        elif 'test' in folder_path:
            return "Test files and test data for validating functionality."
        elif folder_path == 'examples':
            return "Example scripts demonstrating how to use the databento library."
        elif folder_path == 'scripts':
            return "Utility scripts for building, testing, and linting the project."
        elif folder_path == 'notebooks':
            return "Jupyter notebooks with interactive examples and tutorials."
        elif '.github' in folder_path:
            return "GitHub configuration files including workflows and templates."
        elif 'databento/common':
            return "Common utilities and shared functionality used across the databento library."
        elif 'databento/historical':
            return "Historical data API client and endpoints for accessing historical market data."
        elif 'databento/live':
            return "Live data streaming client for real-time market data."
        elif 'databento/reference':
            return "Reference data API client for accessing corporate actions, security master data, and adjustments."
        elif 'api' in folder_path:
            return "API endpoint implementations and request handlers."
        elif 'mockliveserver' in folder_path:
            return "Mock server for testing live data streaming functionality."
        elif 'data' in folder_path:
            return "Test data files for validating data processing and parsing."
        else:
            return f"Documentation for the {folder_name} directory."

    def collect_keywords_from_folder(self, folder_path: str) -> Dict[str, List]:
        """Collect all keywords from _kw.md files in this folder and subfolders."""
        if folder_path == '.':
            docs_folder = self.docs_dir
        else:
            docs_folder = self.docs_dir / folder_path

        all_keywords = defaultdict(list)

        # Find all _kw.md files in this folder and subfolders
        for kw_file in docs_folder.rglob('*_kw.md'):
            rel_path = kw_file.relative_to(docs_folder)

            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract keywords from markdown headings
                keywords = re.findall(r'^### `([^`]+)`', content, re.MULTILINE)

                for kw in keywords:
                    all_keywords[kw].append(str(rel_path))
            except Exception as e:
                print(f"Warning: Could not process {kw_file}: {e}")

        return all_keywords

    def generate_index_md(self, folder_path: str, contents: Dict) -> str:
        """Generate index.md for a folder."""
        doc = []

        if folder_path == '.':
            title = "Databento Python Library - Documentation Index"
            folder_display = "Root"
        else:
            title = f"Index: {folder_path}"
            folder_display = folder_path

        doc.append(f"# {title}\n\n")
        doc.append(f"**Folder:** `{folder_display}`\n\n")
        doc.append("---\n\n")

        # Purpose
        purpose = self.extract_folder_purpose(folder_path)
        doc.append(f"## Purpose\n\n{purpose}\n\n")
        doc.append("---\n\n")

        # Subfolders
        if contents['subfolders']:
            doc.append("## Subfolders\n\n")
            doc.append("| Folder | Description |\n")
            doc.append("|--------|-------------|\n")
            for subfolder in sorted(contents['subfolders']):
                subfolder_path = str(Path(folder_path) / subfolder) if folder_path != '.' else subfolder
                desc = self.extract_folder_purpose(subfolder_path)
                doc.append(f"| [{subfolder}](./{subfolder}/index.md) | {desc[:80]} |\n")
            doc.append("\n---\n\n")

        # Files Documentation
        if contents['doc_files']:
            doc.append("## Files\n\n")
            doc.append("| File | Documentation |\n")
            doc.append("|------|---------------|\n")
            for doc_file in sorted(contents['doc_files']):
                # Remove _docs.md suffix to get original filename
                original_name = doc_file.replace('_docs.md', '')
                doc.append(f"| `{original_name}` | [Documentation](./{doc_file}) · [Keywords](./{doc_file.replace('_docs.md', '_kw.md')}) |\n")
            doc.append("\n---\n\n")

        # Additional files
        if contents['files']:
            doc.append("## Additional Files\n\n")
            for file in sorted(contents['files']):
                doc.append(f"- `{file}`\n")
            doc.append("\n---\n\n")

        # Navigation
        doc.append("## Navigation\n\n")
        if folder_path != '.':
            parent = str(Path(folder_path).parent)
            if parent == '.':
                doc.append("- [← Back to Root](../index.md)\n")
            else:
                doc.append(f"- [← Back to Parent](../index.md)\n")
        doc.append("- [📖 Folder Documentation](./doc.md)\n")
        doc.append("- [🔑 Folder Keywords](./sub.md)\n")
        if folder_path == '.':
            doc.append("- [📚 Comprehensive Book](./comprehensive_book.md)\n")
            doc.append("- [🔍 Global Keywords](./keywords.md)\n")
        doc.append("\n")

        return "".join(doc)

    def generate_doc_md(self, folder_path: str, contents: Dict) -> str:
        """Generate doc.md with narrative context for a folder."""
        doc = []

        if folder_path == '.':
            title = "Databento Python Library - Overview"
        else:
            title = f"Documentation: {folder_path}"

        doc.append(f"# {title}\n\n")
        doc.append("---\n\n")

        # Overview
        doc.append("## Overview\n\n")
        purpose = self.extract_folder_purpose(folder_path)
        doc.append(f"{purpose}\n\n")

        # Detailed description based on folder
        if folder_path == '.':
            doc.append("""
### About Databento

Databento provides historical and live market data through a Python client library. This repository contains
the official Python client for accessing Databento's data APIs.

### Repository Structure

The repository is organized into several key directories:

- **databento/**: Main library source code
- **tests/**: Comprehensive test suite
- **examples/**: Usage examples and tutorials
- **notebooks/**: Interactive Jupyter notebooks
- **scripts/**: Build and development scripts

### Key Features

- **Historical Data**: Access to historical market data through batch and timeseries APIs
- **Live Streaming**: Real-time market data streaming with automatic reconnection
- **Reference Data**: Corporate actions, security master data, and adjustment factors
- **Type Safety**: Full type hints and runtime validation
- **Async Support**: Asynchronous APIs for efficient data streaming
""")
        elif folder_path == 'databento':
            doc.append("""
### Package Structure

The databento package is the main library that users import. It contains:

- **common/**: Shared utilities, types, and validation logic
- **historical/**: Historical data API client
- **live/**: Live streaming data client
- **reference/**: Reference data API client

### Architecture

The library is designed with a modular architecture where each client (historical, live, reference)
operates independently but shares common functionality through the `common` module.
""")
        elif folder_path == 'tests':
            doc.append("""
### Test Organization

Tests are organized to mirror the source code structure:

- Unit tests for each module (test_*.py)
- Integration tests with mock servers
- Test data files for validation
- Fixtures and shared test utilities (conftest.py)

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_historical_batch.py

# Run with coverage
pytest --cov=databento
```
""")
        elif folder_path == 'examples':
            doc.append("""
### Usage Examples

This folder contains practical examples demonstrating how to use the databento library.
Each example is a standalone Python script that can be run directly.

Examples cover:
- Historical data retrieval
- Live data streaming
- Reference data access
- Data format conversions
""")

        # File statistics
        doc.append("\n### Contents\n\n")
        if contents['doc_files']:
            doc.append(f"- **Documented Files**: {len(contents['doc_files'])}\n")
        if contents['subfolders']:
            doc.append(f"- **Subfolders**: {len(contents['subfolders'])}\n")
        doc.append("\n")

        # Links to files
        if contents['doc_files']:
            doc.append("### Files in This Folder\n\n")
            for doc_file in sorted(contents['doc_files'])[:20]:
                original_name = doc_file.replace('_docs.md', '')
                doc.append(f"- [{original_name}](./{doc_file})\n")
            if len(contents['doc_files']) > 20:
                doc.append(f"\n... and {len(contents['doc_files']) - 20} more files\n")
            doc.append("\n")

        doc.append("---\n\n")
        doc.append("## Navigation\n\n")
        doc.append("- [📑 Folder Index](./index.md)\n")
        doc.append("- [🔑 Folder Keywords](./sub.md)\n")
        doc.append("\n")

        return "".join(doc)

    def generate_sub_md(self, folder_path: str, keywords: Dict[str, List]) -> str:
        """Generate sub.md with merged keywords."""
        doc = []

        if folder_path == '.':
            title = "Keywords Index - Root"
        else:
            title = f"Keywords: {folder_path}"

        doc.append(f"# {title}\n\n")
        doc.append(f"**Total Unique Keywords**: {len(keywords)}\n\n")
        doc.append("---\n\n")

        if not keywords:
            doc.append("No keywords found in this folder.\n")
            return "".join(doc)

        # Group keywords alphabetically
        by_letter = defaultdict(list)
        for kw in sorted(keywords.keys(), key=str.lower):
            first_letter = kw[0].upper() if kw else '#'
            if not first_letter.isalpha():
                first_letter = '#'
            by_letter[first_letter].append(kw)

        # Generate A-Z index
        doc.append("## Quick Navigation\n\n")
        for letter in sorted(by_letter.keys()):
            doc.append(f"[{letter}](#{letter.lower()}) · ")
        doc.append("\n\n---\n\n")

        # Generate keyword sections
        for letter in sorted(by_letter.keys()):
            doc.append(f"## {letter}\n\n")

            for kw in sorted(by_letter[letter], key=str.lower):
                files = keywords[kw]
                doc.append(f"### `{kw}`\n\n")
                doc.append(f"Found in {len(files)} file(s):\n\n")

                for file in sorted(set(files))[:10]:  # Limit to 10 files
                    doc.append(f"- [{file}](./{file})\n")

                if len(files) > 10:
                    doc.append(f"\n... and {len(files) - 10} more files\n")

                doc.append("\n")

            doc.append("---\n\n")

        return "".join(doc)

    def process_folder(self, folder_path: str) -> bool:
        """Process a single folder."""
        try:
            print(f"Processing folder: {folder_path}")

            # Get folder contents
            contents = self.get_folder_contents(folder_path)

            # Collect keywords
            keywords = self.collect_keywords_from_folder(folder_path)

            # Generate documentation
            index_md = self.generate_index_md(folder_path, contents)
            doc_md = self.generate_doc_md(folder_path, contents)
            sub_md = self.generate_sub_md(folder_path, keywords)

            # Save files
            if folder_path == '.':
                output_dir = self.docs_dir
            else:
                output_dir = self.docs_dir / folder_path

            output_dir.mkdir(parents=True, exist_ok=True)

            with open(output_dir / 'index.md', 'w', encoding='utf-8') as f:
                f.write(index_md)

            with open(output_dir / 'doc.md', 'w', encoding='utf-8') as f:
                f.write(doc_md)

            with open(output_dir / 'sub.md', 'w', encoding='utf-8') as f:
                f.write(sub_md)

            self.folders_processed += 1
            print(f"✓ Created folder docs for {folder_path} ({len(keywords)} keywords)")
            return True

        except Exception as e:
            print(f"✗ Error processing folder {folder_path}: {e}")
            return False

def main():
    processor = FolderDocProcessor("/home/user/databento-python")

    # Get all folders
    folders = processor.get_all_folders()
    folders_list = sorted(folders, key=lambda x: (x.count('/'), x))

    print(f"\n{'='*70}")
    print(f"Processing {len(folders_list)} folders")
    print(f"{'='*70}\n")

    # Process all folders
    for i, folder in enumerate(folders_list, 1):
        print(f"[{i}/{len(folders_list)}] ", end="")
        processor.process_folder(folder)

    print(f"\n{'='*70}")
    print("Folder Processing Complete!")
    print(f"{'='*70}")
    print(f"Folders Processed: {processor.folders_processed}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    main()
