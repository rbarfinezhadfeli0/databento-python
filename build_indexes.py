#!/usr/bin/env python3
"""
Build comprehensive indexes for all files in the repository.
Extracts metadata and keywords to create books_index.md and keywords.md
"""

import os
import re
import json
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set, Tuple
import ast


class FileMetadata:
    """Metadata extracted from a file"""
    def __init__(self, path: str):
        self.path = path
        self.title = ""
        self.author = ""
        self.year = ""
        self.topics = []
        self.keywords = set()
        self.folder = os.path.dirname(path) or "."
        self.filename = os.path.basename(path)


class IndexBuilder:
    """Build indexes from repository files"""

    def __init__(self, root_dir: str = "."):
        self.root_dir = Path(root_dir)
        self.files_metadata = []
        self.keyword_to_docs = defaultdict(set)

        # Common words to exclude from keywords
        self.stopwords = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
            'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
            'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this',
            'that', 'these', 'those', 'it', 'its', 'if', 'then', 'else', 'when',
            'where', 'which', 'who', 'what', 'how', 'why', 'all', 'any', 'each',
            'every', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same',
            'so', 'than', 'too', 'very', 'just', 'also', 'am', 'get', 'set',
            'use', 'used', 'using', 'new', 'old', 'first', 'last', 'one', 'two'
        }

    def scan_all_files(self):
        """Scan all relevant files in the repository"""
        print("Scanning files...")

        file_patterns = ['*.py', '*.md', '*.txt', '*.rst', '*.ipynb']

        for pattern in file_patterns:
            for filepath in self.root_dir.rglob(pattern):
                # Skip hidden files and .git directory
                if any(part.startswith('.') for part in filepath.parts):
                    continue

                relative_path = filepath.relative_to(self.root_dir)
                print(f"  Processing: {relative_path}")

                metadata = self.extract_metadata(filepath)
                if metadata:
                    self.files_metadata.append(metadata)

        print(f"Scanned {len(self.files_metadata)} files")

    def extract_metadata(self, filepath: Path) -> FileMetadata:
        """Extract metadata from a file based on its type"""
        relative_path = str(filepath.relative_to(self.root_dir))
        metadata = FileMetadata(relative_path)

        try:
            if filepath.suffix == '.py':
                self._extract_python_metadata(filepath, metadata)
            elif filepath.suffix == '.md':
                self._extract_markdown_metadata(filepath, metadata)
            elif filepath.suffix == '.ipynb':
                self._extract_notebook_metadata(filepath, metadata)
            elif filepath.suffix in ['.txt', '.rst']:
                self._extract_text_metadata(filepath, metadata)

            # Set default title if not found
            if not metadata.title:
                metadata.title = metadata.filename

        except Exception as e:
            print(f"    Warning: Error processing {relative_path}: {e}")
            metadata.title = metadata.filename

        return metadata

    def _extract_python_metadata(self, filepath: Path, metadata: FileMetadata):
        """Extract metadata from Python files"""
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Extract module docstring
        try:
            tree = ast.parse(content)
            docstring = ast.get_docstring(tree)
            if docstring:
                lines = docstring.strip().split('\n')
                metadata.title = lines[0] if lines else metadata.filename
                metadata.topics.append(docstring[:200])
        except:
            pass

        # Extract classes and functions as topics
        try:
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    metadata.topics.append(f"Class: {node.name}")
                    metadata.keywords.add(node.name.lower())
                elif isinstance(node, ast.FunctionDef):
                    if not node.name.startswith('_'):
                        metadata.keywords.add(node.name.lower())
        except:
            pass

        # If no title found, use the module name
        if not metadata.title or metadata.title == metadata.filename:
            module_name = filepath.stem.replace('_', ' ').title()
            metadata.title = f"{module_name} Module"

        # Extract keywords from content
        self._extract_keywords_from_text(content, metadata)

    def _extract_markdown_metadata(self, filepath: Path, metadata: FileMetadata):
        """Extract metadata from Markdown files"""
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Extract first header as title
        header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if header_match:
            metadata.title = header_match.group(1).strip()
        else:
            metadata.title = filepath.stem.replace('_', ' ').replace('-', ' ').title()

        # Extract all headers as topics
        headers = re.findall(r'^#{1,6}\s+(.+)$', content, re.MULTILINE)
        metadata.topics = headers[:10]  # Limit to first 10 headers

        # Look for author in metadata or content
        author_match = re.search(r'(?:author|by):\s*(.+)', content, re.IGNORECASE)
        if author_match:
            metadata.author = author_match.group(1).strip()

        # Look for year
        year_match = re.search(r'(?:year|date|copyright):\s*(\d{4})', content, re.IGNORECASE)
        if year_match:
            metadata.year = year_match.group(1)

        # Extract keywords
        self._extract_keywords_from_text(content, metadata)

    def _extract_notebook_metadata(self, filepath: Path, metadata: FileMetadata):
        """Extract metadata from Jupyter notebooks"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                notebook = json.load(f)

            # Extract title from first markdown cell
            for cell in notebook.get('cells', []):
                if cell.get('cell_type') == 'markdown':
                    source = ''.join(cell.get('source', []))
                    header_match = re.search(r'^#\s+(.+)$', source, re.MULTILINE)
                    if header_match:
                        metadata.title = header_match.group(1).strip()
                        break

            if not metadata.title:
                metadata.title = filepath.stem.replace('_', ' ').replace('-', ' ').title()

            # Extract text from all cells for keywords
            all_text = []
            for cell in notebook.get('cells', []):
                source = ''.join(cell.get('source', []))
                all_text.append(source)

            combined_text = '\n'.join(all_text)
            self._extract_keywords_from_text(combined_text, metadata)

        except:
            metadata.title = filepath.stem.replace('_', ' ').replace('-', ' ').title()

    def _extract_text_metadata(self, filepath: Path, metadata: FileMetadata):
        """Extract metadata from text files"""
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Use first line as title if it looks like a title
        lines = content.strip().split('\n')
        if lines:
            first_line = lines[0].strip()
            if len(first_line) < 100 and first_line:
                metadata.title = first_line
            else:
                metadata.title = filepath.stem.replace('_', ' ').replace('-', ' ').title()

        # Extract keywords
        self._extract_keywords_from_text(content, metadata)

    def _extract_keywords_from_text(self, text: str, metadata: FileMetadata):
        """Extract meaningful keywords from text"""
        # Remove code blocks and special characters
        text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
        text = re.sub(r'`[^`]+`', '', text)

        # Extract words
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())

        # Count word frequency
        word_freq = defaultdict(int)
        for word in words:
            if word not in self.stopwords and len(word) > 3:
                word_freq[word] += 1

        # Get top keywords (appearing at least twice or very relevant)
        top_keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:30]

        for word, freq in top_keywords:
            if freq >= 2 or len(word) > 8:  # Include if frequent or long (technical term)
                metadata.keywords.add(word)

    def build_keyword_index(self):
        """Build keyword to documents mapping"""
        print("Building keyword index...")

        for file_meta in self.files_metadata:
            for keyword in file_meta.keywords:
                self.keyword_to_docs[keyword].add(file_meta.path)

        print(f"Indexed {len(self.keyword_to_docs)} unique keywords")

    def write_books_index(self):
        """Write the books_index.md file"""
        print("Writing books_index.md...")

        output_path = self.root_dir / 'indexes' / 'books_index.md'
        output_path.parent.mkdir(exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("# Books and Documents Index\n\n")
            f.write(f"*Auto-generated index of {len(self.files_metadata)} files*\n\n")
            f.write("---\n\n")

            # Section 1: By Title (A-Z)
            f.write("## By Title (A-Z)\n\n")

            sorted_by_title = sorted(self.files_metadata, key=lambda x: x.title.lower())

            current_letter = ''
            for file_meta in sorted_by_title:
                first_letter = file_meta.title[0].upper() if file_meta.title else '#'

                if first_letter != current_letter:
                    current_letter = first_letter
                    f.write(f"\n### {current_letter}\n\n")

                # Write entry
                f.write(f"- **[{file_meta.title}]({file_meta.path})**")

                if file_meta.author:
                    f.write(f" - *{file_meta.author}*")
                if file_meta.year:
                    f.write(f" ({file_meta.year})")

                f.write(f"\n  - Path: `{file_meta.path}`\n")

                if file_meta.topics:
                    topics_str = ', '.join(file_meta.topics[:5])
                    if len(topics_str) > 200:
                        topics_str = topics_str[:200] + '...'
                    f.write(f"  - Topics: {topics_str}\n")

                f.write("\n")

            # Section 2: By Folder
            f.write("\n---\n\n")
            f.write("## By Folder\n\n")

            # Group by folder
            folder_groups = defaultdict(list)
            for file_meta in self.files_metadata:
                folder_groups[file_meta.folder].append(file_meta)

            # Sort folders
            for folder in sorted(folder_groups.keys()):
                files = sorted(folder_groups[folder], key=lambda x: x.filename.lower())

                f.write(f"\n### {folder}/\n\n")

                for file_meta in files:
                    f.write(f"- **[{file_meta.title}]({file_meta.path})**")
                    if file_meta.author:
                        f.write(f" - *{file_meta.author}*")
                    if file_meta.year:
                        f.write(f" ({file_meta.year})")
                    f.write("\n")

                f.write("\n")

        print(f"  Written to {output_path}")

    def write_keywords_index(self):
        """Write the keywords.md file"""
        print("Writing keywords.md...")

        output_path = self.root_dir / 'indexes' / 'keywords.md'
        output_path.parent.mkdir(exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("# Keywords Index\n\n")
            f.write(f"*Auto-generated index of {len(self.keyword_to_docs)} keywords from {len(self.files_metadata)} documents*\n\n")
            f.write("---\n\n")

            # Sort keywords alphabetically
            sorted_keywords = sorted(self.keyword_to_docs.items(), key=lambda x: x[0].lower())

            current_letter = ''
            for keyword, doc_paths in sorted_keywords:
                first_letter = keyword[0].upper() if keyword else '#'

                if first_letter != current_letter:
                    current_letter = first_letter
                    f.write(f"\n## {current_letter}\n\n")

                # Write keyword entry
                f.write(f"### {keyword}\n\n")

                # Sort document paths
                sorted_paths = sorted(doc_paths)

                for doc_path in sorted_paths:
                    # Find the file metadata for title
                    file_meta = next((fm for fm in self.files_metadata if fm.path == doc_path), None)
                    if file_meta:
                        f.write(f"- [{file_meta.title}]({doc_path})\n")
                    else:
                        f.write(f"- [{doc_path}]({doc_path})\n")

                f.write("\n")

        print(f"  Written to {output_path}")

    def run(self):
        """Run the complete indexing process"""
        print("=" * 60)
        print("Building Indexes")
        print("=" * 60)

        self.scan_all_files()
        self.build_keyword_index()
        self.write_books_index()
        self.write_keywords_index()

        print("=" * 60)
        print("Index building complete!")
        print("=" * 60)


if __name__ == '__main__':
    builder = IndexBuilder()
    builder.run()
