#!/usr/bin/env python3
"""
File Documentation Processor
Generates comprehensive _docs.md and _kw.md files for each source file.
"""

import os
import json
import re
import hashlib
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime
from typing import Dict, List, Set, Tuple

class FileDocProcessor:
    def __init__(self, repo_root: str, docs_dir: str = "docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.progress_log = self.docs_dir / ".progress.log"
        self.processed_files = self._load_progress()
        self.stats = {
            'files_processed': 0,
            'docs_created': 0,
            'words_written': 0,
            'keywords_extracted': 0
        }

    def _load_progress(self) -> Set[str]:
        """Load list of already processed files."""
        processed = set()
        if self.progress_log.exists():
            with open(self.progress_log, 'r') as f:
                for line in f:
                    if line.startswith('PROCESSED:'):
                        processed.add(line.split(':', 1)[1].strip())
        return processed

    def _log_progress(self, filepath: str, status: str, details: str = ""):
        """Log processing progress."""
        timestamp = datetime.now().isoformat()
        with open(self.progress_log, 'a') as f:
            f.write(f"{timestamp} | {status} | {filepath} | {details}\n")

    def count_words(self, text: str) -> int:
        """Count words in text."""
        return len(re.findall(r'\b\w+\b', text))

    def extract_keywords_from_python(self, content: str, filepath: str) -> Dict[str, Dict]:
        """Extract keywords from Python code."""
        keywords = {}

        # Extract imports
        import_pattern = r'^(?:from\s+([\w.]+)\s+)?import\s+([\w.,\s()]+)$'
        for match in re.finditer(import_pattern, content, re.MULTILINE):
            module = match.group(1) or ""
            imports = match.group(2)
            for imp in re.findall(r'\w+', imports):
                keywords[imp] = {
                    'type': 'import',
                    'context': f"Imported from {module or 'stdlib'}",
                    'locations': [match.start()]
                }

        # Extract class definitions with docstrings
        class_pattern = r'class\s+(\w+)(?:\([^)]*\))?:\s*(?:"""([^"]+)""")?'
        for match in re.finditer(class_pattern, content, re.DOTALL):
            class_name = match.group(1)
            docstring = (match.group(2) or "").strip()
            keywords[class_name] = {
                'type': 'class',
                'context': docstring[:200] if docstring else f"Class definition: {class_name}",
                'locations': [match.start()]
            }

        # Extract function/method definitions
        func_pattern = r'(?:async\s+)?def\s+(\w+)\s*\([^)]*\)(?:\s*->\s*[\w\[\],\s]+)?:\s*(?:"""([^"]+)""")?'
        for match in re.finditer(func_pattern, content, re.DOTALL):
            func_name = match.group(1)
            if func_name.startswith('_') and not func_name.startswith('__'):
                continue  # Skip private methods
            docstring = (match.group(2) or "").strip()
            keywords[func_name] = {
                'type': 'function',
                'context': docstring[:200] if docstring else f"Function: {func_name}",
                'locations': [match.start()]
            }

        # Extract constants (UPPER_CASE variables)
        const_pattern = r'^([A-Z_][A-Z0-9_]*)\s*=\s*([^\n]+)'
        for match in re.finditer(const_pattern, content, re.MULTILINE):
            const_name = match.group(1)
            value = match.group(2).strip()[:100]
            keywords[const_name] = {
                'type': 'constant',
                'context': f"Constant = {value}",
                'locations': [match.start()]
            }

        # Extract type hints and annotations
        type_pattern = r':\s*([\w\[\],\s.]+?)(?:\s*=|\s*,|\s*\))'
        for match in re.finditer(type_pattern, content):
            type_hint = match.group(1).strip()
            for word in re.findall(r'\b[A-Z]\w+\b', type_hint):
                if word not in keywords:
                    keywords[word] = {
                        'type': 'type_hint',
                        'context': f"Type annotation: {type_hint}",
                        'locations': [match.start()]
                    }

        return keywords

    def extract_keywords_generic(self, content: str, filepath: str) -> Dict[str, Dict]:
        """Extract keywords from generic text files."""
        keywords = {}

        # Extract capitalized words (potential important terms)
        cap_words = re.findall(r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)*\b', content)
        word_freq = Counter(cap_words)

        # Keep words that appear at least twice
        for word, count in word_freq.most_common(100):
            if count >= 2 and len(word) > 3:
                keywords[word] = {
                    'type': 'term',
                    'context': f"Appears {count} times in {Path(filepath).name}",
                    'locations': []
                }

        # Extract URLs
        url_pattern = r'https?://[\w\-._~:/?#[\]@!$&\'()*+,;=%]+'
        for match in re.finditer(url_pattern, content):
            url = match.group(0)
            domain = re.search(r'https?://([^/]+)', url).group(1)
            keywords[domain] = {
                'type': 'url',
                'context': f"External link: {url}",
                'locations': [match.start()]
            }

        return keywords

    def analyze_python_file(self, content: str, filepath: str) -> Dict:
        """Comprehensive Python file analysis."""
        analysis = {
            'imports': [],
            'classes': [],
            'functions': [],
            'async_functions': [],
            'decorators': [],
            'constants': [],
            'type_hints': [],
            'docstrings': [],
            'complexity_indicators': {}
        }

        # Imports
        for match in re.finditer(r'^(?:from\s+[\w.]+\s+)?import\s+.+$', content, re.MULTILINE):
            analysis['imports'].append(match.group(0).strip())

        # Classes with full context
        class_pattern = r'((?:@\w+(?:\([^)]*\))?\n)*class\s+(\w+)(?:\([^)]*\))?:(?:\n\s+"""([^"]+)""")?)'
        for match in re.finditer(class_pattern, content, re.DOTALL):
            full_def = match.group(1)
            class_name = match.group(2)
            docstring = (match.group(3) or "").strip()
            analysis['classes'].append({
                'name': class_name,
                'docstring': docstring,
                'decorators': re.findall(r'@(\w+)', full_def)
            })

        # Functions/Methods
        func_pattern = r'((?:@\w+(?:\([^)]*\))?\n)*(async\s+)?def\s+(\w+)\s*\(([^)]*)\)(?:\s*->\s*([\w\[\],\s.]+))?:(?:\n\s+"""([^"]+)""")?)'
        for match in re.finditer(func_pattern, content, re.DOTALL):
            full_def = match.group(0)
            is_async = bool(match.group(2))
            func_name = match.group(3)
            params = match.group(4)
            return_type = (match.group(5) or "").strip()
            docstring = (match.group(6) or "").strip()

            func_info = {
                'name': func_name,
                'async': is_async,
                'params': params,
                'return_type': return_type,
                'docstring': docstring,
                'decorators': re.findall(r'@(\w+)', full_def)
            }

            if is_async:
                analysis['async_functions'].append(func_info)
            else:
                analysis['functions'].append(func_info)

        # Constants
        for match in re.finditer(r'^([A-Z_][A-Z0-9_]*)\s*=', content, re.MULTILINE):
            analysis['constants'].append(match.group(1))

        # Complexity indicators
        analysis['complexity_indicators'] = {
            'total_lines': len(content.splitlines()),
            'code_lines': len([l for l in content.splitlines() if l.strip() and not l.strip().startswith('#')]),
            'num_classes': len(analysis['classes']),
            'num_functions': len(analysis['functions']) + len(analysis['async_functions']),
            'num_imports': len(analysis['imports']),
            'has_type_hints': '->' in content or ': ' in content,
            'has_docstrings': '"""' in content or "'''" in content,
            'has_tests': 'test_' in filepath or 'conftest' in filepath,
            'has_async': len(analysis['async_functions']) > 0
        }

        return analysis

    def generate_docs_md(self, filepath: str, content: str, analysis: Dict) -> str:
        """Generate comprehensive _docs.md file."""
        filename = Path(filepath).name
        file_path = Path(filepath)

        # Build documentation
        doc = []
        doc.append(f"# Documentation: {filepath}\n")
        doc.append(f"**File Path:** `{filepath}`\n")
        doc.append(f"**File Size:** {len(content)} bytes\n")
        doc.append(f"**Lines of Code:** {len(content.splitlines())}\n")
        doc.append(f"**Last Analyzed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        doc.append("\n---\n")

        # Table of Contents
        doc.append("## Table of Contents\n")
        doc.append("1. [File Metadata](#file-metadata)\n")
        doc.append("2. [Original Source Code](#original-source-code)\n")
        doc.append("3. [High-Level Overview](#high-level-overview)\n")
        doc.append("4. [Detailed Walkthrough](#detailed-walkthrough)\n")
        doc.append("5. [Usage Examples](#usage-examples)\n")
        doc.append("6. [Performance & Security Notes](#performance--security-notes)\n")
        doc.append("7. [Related Files](#related-files)\n")
        doc.append("8. [Testing](#testing)\n")
        doc.append("\n---\n")

        # 1. File Metadata
        doc.append("## File Metadata\n")
        doc.append(f"- **Filename:** `{filename}`\n")
        doc.append(f"- **Extension:** `{file_path.suffix}`\n")
        doc.append(f"- **Directory:** `{file_path.parent}`\n")
        doc.append(f"- **Relative Path:** `{filepath}`\n")

        if filepath.endswith('.py'):
            comp = analysis.get('complexity_indicators', {})
            doc.append(f"- **Total Lines:** {comp.get('total_lines', 0)}\n")
            doc.append(f"- **Code Lines:** {comp.get('code_lines', 0)}\n")
            doc.append(f"- **Number of Classes:** {comp.get('num_classes', 0)}\n")
            doc.append(f"- **Number of Functions:** {comp.get('num_functions', 0)}\n")
            doc.append(f"- **Has Type Hints:** {'Yes' if comp.get('has_type_hints') else 'No'}\n")
            doc.append(f"- **Has Docstrings:** {'Yes' if comp.get('has_docstrings') else 'No'}\n")
            doc.append(f"- **Has Async Code:** {'Yes' if comp.get('has_async') else 'No'}\n")
            doc.append(f"- **Is Test File:** {'Yes' if comp.get('has_tests') else 'No'}\n")

        doc.append("\n---\n")

        # 2. Original Source Code
        doc.append("## Original Source Code\n")
        doc.append(f"```{file_path.suffix[1:] if file_path.suffix else ''}\n")
        # Truncate very large files
        if len(content) > 500000:
            doc.append(content[:250000])
            doc.append("\n\n... [Content truncated - file too large] ...\n\n")
            doc.append(content[-250000:])
        else:
            doc.append(content)
        doc.append("\n```\n")
        doc.append("\n---\n")

        # 3. High-Level Overview
        doc.append("## High-Level Overview\n")

        if filepath.endswith('.py'):
            doc.append(self._generate_python_overview(filepath, analysis))
        else:
            doc.append(self._generate_generic_overview(filepath, content))

        doc.append("\n---\n")

        # 4. Detailed Walkthrough
        doc.append("## Detailed Walkthrough\n")

        if filepath.endswith('.py'):
            doc.append(self._generate_python_walkthrough(analysis))
        else:
            doc.append(self._generate_generic_walkthrough(content))

        doc.append("\n---\n")

        # 5. Usage Examples
        doc.append("## Usage Examples\n")
        doc.append(self._generate_usage_examples(filepath, content, analysis))
        doc.append("\n---\n")

        # 6. Performance & Security Notes
        doc.append("## Performance & Security Notes\n")
        doc.append(self._generate_security_notes(filepath, content))
        doc.append("\n---\n")

        # 7. Related Files
        doc.append("## Related Files\n")
        doc.append(self._generate_related_files(filepath, content))
        doc.append("\n---\n")

        # 8. Testing
        doc.append("## Testing\n")
        doc.append(self._generate_testing_info(filepath, content, analysis))
        doc.append("\n---\n")

        return "".join(doc)

    def _generate_python_overview(self, filepath: str, analysis: Dict) -> str:
        """Generate overview for Python files."""
        parts = []
        filename = Path(filepath).name

        # Purpose detection
        if 'test_' in filename or 'conftest' in filename:
            parts.append(f"### Purpose\n\nThis is a **test file** for the databento-python project. ")
            parts.append("It contains unit tests and test fixtures to ensure code quality and correctness.\n\n")
        elif '__init__.py' in filename:
            parts.append(f"### Purpose\n\nThis is a **package initialization file** for the `{Path(filepath).parent.name}` module. ")
            parts.append("It defines the public API and initializes the package namespace.\n\n")
        elif 'client' in filename.lower():
            parts.append(f"### Purpose\n\nThis file implements a **client** class for interacting with databento services. ")
            parts.append("It provides the main interface for making API requests and handling responses.\n\n")
        elif 'api' in str(filepath):
            parts.append(f"### Purpose\n\nThis file contains **API endpoint definitions** and request handlers. ")
            parts.append("It implements the communication layer between the client and databento services.\n\n")
        else:
            parts.append(f"### Purpose\n\nThis Python module provides core functionality for the databento-python library. ")

        # Key components
        parts.append("### Key Components\n\n")

        if analysis.get('classes'):
            parts.append(f"**Classes ({len(analysis['classes'])}):**\n")
            for cls in analysis['classes'][:10]:  # Limit to first 10
                parts.append(f"- `{cls['name']}`: {cls['docstring'][:100] if cls['docstring'] else 'Class definition'}\n")
            if len(analysis['classes']) > 10:
                parts.append(f"- ... and {len(analysis['classes']) - 10} more classes\n")
            parts.append("\n")

        funcs = analysis.get('functions', []) + analysis.get('async_functions', [])
        if funcs:
            parts.append(f"**Functions ({len(funcs)}):**\n")
            for func in funcs[:10]:  # Limit to first 10
                async_marker = "(async) " if func.get('async') else ""
                parts.append(f"- `{async_marker}{func['name']}`: {func['docstring'][:100] if func['docstring'] else 'Function definition'}\n")
            if len(funcs) > 10:
                parts.append(f"- ... and {len(funcs) - 10} more functions\n")
            parts.append("\n")

        if analysis.get('imports'):
            parts.append(f"**Dependencies:** {len(analysis['imports'])} import statements\n\n")

        return "".join(parts)

    def _generate_generic_overview(self, filepath: str, content: str) -> str:
        """Generate overview for non-Python files."""
        filename = Path(filepath).name
        ext = Path(filepath).suffix

        parts = []

        # File type detection
        if ext == '.md':
            parts.append(f"### Purpose\n\nThis is a **Markdown documentation file**. ")
            if 'README' in filename:
                parts.append("It serves as the main documentation and entry point for the repository.\n\n")
            elif 'CHANGELOG' in filename:
                parts.append("It documents the version history and changes made to the project.\n\n")
            elif 'CONTRIBUTING' in filename:
                parts.append("It provides guidelines for contributing to the project.\n\n")
            else:
                parts.append("It contains textual documentation for the project.\n\n")
        elif ext == '.toml':
            parts.append(f"### Purpose\n\nThis is a **TOML configuration file**. ")
            if 'pyproject' in filename:
                parts.append("It defines the Python project configuration, dependencies, and build settings.\n\n")
        elif ext == '.yml' or ext == '.yaml':
            parts.append(f"### Purpose\n\nThis is a **YAML configuration file**. ")
            if '.github/workflows' in filepath:
                parts.append("It defines a GitHub Actions workflow for CI/CD automation.\n\n")
        elif ext == '.sh':
            parts.append(f"### Purpose\n\nThis is a **shell script** for automation tasks. ")
        elif ext == '.json' or ext == '.jsonl':
            parts.append(f"### Purpose\n\nThis is a **JSON data file** containing structured data. ")
        elif ext == '.txt' or ext == '':
            parts.append(f"### Purpose\n\nThis is a **text file**. ")
        else:
            parts.append(f"### Purpose\n\nThis file is of type `{ext}`. ")

        # Content summary
        lines = content.splitlines()
        parts.append(f"### Content Summary\n\n")
        parts.append(f"- **Total Lines:** {len(lines)}\n")
        parts.append(f"- **Total Characters:** {len(content)}\n")
        parts.append(f"- **Total Words:** {self.count_words(content)}\n\n")

        # First few lines preview
        if lines:
            parts.append("**Preview (first 10 lines):**\n```\n")
            parts.append("\n".join(lines[:10]))
            if len(lines) > 10:
                parts.append(f"\n... ({len(lines) - 10} more lines)")
            parts.append("\n```\n\n")

        return "".join(parts)

    def _generate_python_walkthrough(self, analysis: Dict) -> str:
        """Generate detailed walkthrough for Python files."""
        parts = []

        # Imports section
        if analysis.get('imports'):
            parts.append("### Imports\n\n")
            parts.append("The file imports the following dependencies:\n\n")
            parts.append("```python\n")
            parts.append("\n".join(analysis['imports'][:30]))  # Limit to 30 imports
            if len(analysis['imports']) > 30:
                parts.append(f"\n... and {len(analysis['imports']) - 30} more imports")
            parts.append("\n```\n\n")

        # Classes section
        if analysis.get('classes'):
            parts.append("### Classes\n\n")
            for i, cls in enumerate(analysis['classes'], 1):
                parts.append(f"#### {i}. `{cls['name']}`\n\n")
                if cls.get('decorators'):
                    parts.append(f"**Decorators:** `{'`, `'.join(cls['decorators'])}`\n\n")
                if cls.get('docstring'):
                    parts.append(f"**Description:**\n{cls['docstring']}\n\n")
                else:
                    parts.append(f"**Description:** Class `{cls['name']}` (no docstring provided)\n\n")

        # Functions section
        funcs = analysis.get('functions', []) + analysis.get('async_functions', [])
        if funcs:
            parts.append("### Functions\n\n")
            for i, func in enumerate(funcs, 1):
                async_marker = " (async)" if func.get('async') else ""
                parts.append(f"#### {i}. `{func['name']}`{async_marker}\n\n")

                if func.get('decorators'):
                    parts.append(f"**Decorators:** `{'`, `'.join(func['decorators'])}`\n\n")

                parts.append(f"**Signature:**\n```python\n")
                if func.get('async'):
                    parts.append("async ")
                parts.append(f"def {func['name']}({func.get('params', '')})")
                if func.get('return_type'):
                    parts.append(f" -> {func['return_type']}")
                parts.append("\n```\n\n")

                if func.get('docstring'):
                    parts.append(f"**Description:**\n{func['docstring']}\n\n")
                else:
                    parts.append(f"**Description:** Function `{func['name']}` (no docstring provided)\n\n")

        # Constants section
        if analysis.get('constants'):
            parts.append("### Constants\n\n")
            for const in analysis['constants']:
                parts.append(f"- `{const}`\n")
            parts.append("\n")

        return "".join(parts)

    def _generate_generic_walkthrough(self, content: str) -> str:
        """Generate walkthrough for non-Python files."""
        parts = []
        parts.append("This file contains textual content. See the Original Source Code section above for the complete content.\n\n")

        # Section detection for markdown
        if '##' in content or '#' in content:
            parts.append("### Sections Detected\n\n")
            headers = re.findall(r'^(#{1,6})\s+(.+)$', content, re.MULTILINE)
            for level, title in headers[:20]:
                indent = "  " * (len(level) - 1)
                parts.append(f"{indent}- {title}\n")
            if len(headers) > 20:
                parts.append(f"\n... and {len(headers) - 20} more sections\n")
            parts.append("\n")

        return "".join(parts)

    def _generate_usage_examples(self, filepath: str, content: str, analysis: Dict) -> str:
        """Generate usage examples."""
        parts = []

        if filepath.endswith('.py'):
            # Look for example code in docstrings
            examples = re.findall(r'>>>(.+?)(?:\n>>>|\n\n)', content, re.DOTALL)
            if examples:
                parts.append("### Code Examples from Docstrings\n\n")
                for i, example in enumerate(examples[:5], 1):
                    parts.append(f"**Example {i}:**\n```python\n{example.strip()}\n```\n\n")

            # Generate import example
            if 'client' in filepath.lower() and analysis.get('classes'):
                main_class = analysis['classes'][0]['name']
                module_path = filepath.replace('/', '.').replace('.py', '')
                parts.append("### Basic Import Example\n\n")
                parts.append(f"```python\nfrom {module_path} import {main_class}\n\n")
                parts.append(f"# Create an instance\nclient = {main_class}()\n```\n\n")

        else:
            if 'example' in filepath.lower() or 'examples/' in filepath:
                parts.append("This file itself is an example file. See the source code above for usage patterns.\n\n")
            else:
                parts.append("No specific usage examples available for this file type.\n\n")

        if not parts:
            parts.append("No usage examples found. Refer to the source code and related test files.\n\n")

        return "".join(parts)

    def _generate_security_notes(self, filepath: str, content: str) -> str:
        """Generate security and performance notes."""
        parts = []
        concerns = []

        # Security checks
        if 'password' in content.lower() or 'secret' in content.lower():
            concerns.append("- **Security:** File contains references to passwords or secrets. Ensure proper credential management.")

        if 'api_key' in content.lower() or 'token' in content.lower():
            concerns.append("- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.")

        if 'eval(' in content or 'exec(' in content:
            concerns.append("- **Security Warning:** File uses `eval()` or `exec()` which can be dangerous if used with untrusted input.")

        if 'shell=True' in content:
            concerns.append("- **Security Warning:** File uses `shell=True` in subprocess calls, which can be vulnerable to command injection.")

        if re.search(r'sql.*%|f".*{.*}.*sql', content, re.IGNORECASE):
            concerns.append("- **Security:** Possible SQL query construction. Ensure parameterized queries are used to prevent SQL injection.")

        # Performance notes
        if 'sleep(' in content:
            concerns.append("- **Performance:** File contains `sleep()` calls which may impact performance in async contexts.")

        if re.search(r'for\s+\w+\s+in.*:\s*for\s+\w+\s+in', content):
            concerns.append("- **Performance:** Nested loops detected. Consider optimization for large datasets.")

        if concerns:
            parts.append("### Security & Performance Concerns\n\n")
            parts.append("\n".join(concerns))
            parts.append("\n\n")
        else:
            parts.append("No significant security or performance concerns detected.\n\n")

        # Best practices
        if filepath.endswith('.py'):
            parts.append("### Best Practices\n\n")
            if '"""' in content or "'''" in content:
                parts.append("- ✓ File uses docstrings for documentation\n")
            if '->' in content:
                parts.append("- ✓ File uses type hints for better code clarity\n")
            if 'typing' in content:
                parts.append("- ✓ File imports typing module for advanced type annotations\n")
            if 'logging' in content:
                parts.append("- ✓ File uses logging instead of print statements\n")
            parts.append("\n")

        return "".join(parts)

    def _generate_related_files(self, filepath: str, content: str) -> str:
        """Generate links to related files."""
        parts = []
        related = set()

        # Find import-based relationships for Python files
        if filepath.endswith('.py'):
            # Look for relative imports
            rel_imports = re.findall(r'from\s+\.([\w.]*)\s+import', content)
            for imp in rel_imports:
                if imp:
                    related_path = str(Path(filepath).parent / imp.replace('.', '/'))
                    related.add(f"{related_path}.py")

            # Look for absolute imports within databento
            abs_imports = re.findall(r'from\s+databento\.([\w.]+)\s+import', content)
            for imp in abs_imports:
                related_path = f"databento/{imp.replace('.', '/')}.py"
                related.add(related_path)

        # Test file relationships
        if 'test_' in filepath:
            # Link to the module being tested
            module_name = Path(filepath).name.replace('test_', '').replace('.py', '')
            related.add(f"databento/**/{module_name}.py")
        elif not filepath.startswith('tests/'):
            # Link to potential test file
            module_name = Path(filepath).stem
            related.add(f"tests/**/test_{module_name}.py")

        # Config file relationships
        if 'pyproject.toml' in filepath:
            related.add("README.md")
            related.add("CHANGELOG.md")

        if related:
            parts.append("### Directly Related Files\n\n")
            for rel_file in sorted(related):
                # Create relative link
                parts.append(f"- [{rel_file}](../../{rel_file})\n")
            parts.append("\n")
        else:
            parts.append("No direct file relationships detected.\n\n")

        # Folder context
        folder = Path(filepath).parent
        parts.append(f"### Folder Context\n\nThis file is part of the `{folder}` directory. ")
        parts.append(f"See the folder documentation at [folder index](../index.md).\n\n")

        return "".join(parts)

    def _generate_testing_info(self, filepath: str, content: str, analysis: Dict) -> str:
        """Generate testing information."""
        parts = []

        if 'test_' in filepath or 'conftest' in filepath:
            parts.append("### Test File Information\n\n")
            parts.append("This is a test file. ")

            # Count test functions
            test_funcs = [f for f in analysis.get('functions', []) + analysis.get('async_functions', [])
                         if f['name'].startswith('test_')]
            if test_funcs:
                parts.append(f"It contains **{len(test_funcs)} test functions**:\n\n")
                for func in test_funcs[:20]:
                    parts.append(f"- `{func['name']}`: {func.get('docstring', 'No description')[:80]}\n")
                if len(test_funcs) > 20:
                    parts.append(f"- ... and {len(test_funcs) - 20} more tests\n")
                parts.append("\n")

            # Fixtures
            fixtures = [f for f in analysis.get('functions', [])
                       if any('@pytest.fixture' in d or '@fixture' in d for d in f.get('decorators', []))]
            if fixtures:
                parts.append(f"\n**Test Fixtures ({len(fixtures)}):**\n")
                for fix in fixtures:
                    parts.append(f"- `{fix['name']}`\n")
                parts.append("\n")

            parts.append("### Running Tests\n\n")
            parts.append("```bash\n")
            parts.append(f"# Run this specific test file\n")
            parts.append(f"pytest {filepath}\n\n")
            parts.append(f"# Run with verbose output\n")
            parts.append(f"pytest {filepath} -v\n\n")
            parts.append(f"# Run with coverage\n")
            parts.append(f"pytest {filepath} --cov\n")
            parts.append("```\n\n")

        else:
            parts.append("### Testing This Module\n\n")
            module_name = Path(filepath).stem
            parts.append(f"Tests for this module may be located in:\n")
            parts.append(f"- `tests/test_{module_name}.py`\n")
            parts.append(f"- `tests/**/test_*{module_name}*.py`\n\n")
            parts.append("Run all tests:\n```bash\npytest\n```\n\n")

        return "".join(parts)

    def generate_keywords_md(self, filepath: str, keywords: Dict[str, Dict]) -> str:
        """Generate _kw.md keyword documentation."""
        doc = []
        doc.append(f"# Keywords: {filepath}\n\n")
        doc.append(f"**Total Keywords Extracted:** {len(keywords)}\n")
        doc.append(f"**Source File:** [{filepath}](./{Path(filepath).name}_docs.md)\n\n")
        doc.append("---\n\n")

        # Group keywords by type
        by_type = defaultdict(list)
        for kw, info in keywords.items():
            by_type[info['type']].append((kw, info))

        # Sort types
        type_order = ['class', 'function', 'constant', 'import', 'type_hint', 'term', 'url']
        for kw_type in type_order:
            if kw_type not in by_type:
                continue

            items = sorted(by_type[kw_type], key=lambda x: x[0])
            type_name = kw_type.replace('_', ' ').title()

            doc.append(f"## {type_name}s\n\n")

            for kw, info in items[:100]:  # Limit to 100 per type
                doc.append(f"### `{kw}`\n\n")
                doc.append(f"**Type:** {kw_type}\n\n")
                doc.append(f"**Context:** {info['context']}\n\n")
                doc.append(f"**Documentation:** See [{filepath}](./{Path(filepath).name}_docs.md)\n\n")
                doc.append("---\n\n")

        return "".join(doc)

    def process_file(self, filepath: str, force: bool = False) -> bool:
        """Process a single file and generate documentation."""
        if not force and filepath in self.processed_files:
            print(f"Skipping {filepath} (already processed)")
            return False

        try:
            # Read file
            full_path = self.repo_root / filepath
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            print(f"Processing: {filepath} ({len(content)} bytes)")

            # Analyze file
            analysis = {}
            if filepath.endswith('.py'):
                analysis = self.analyze_python_file(content, filepath)
                keywords = self.extract_keywords_from_python(content, filepath)
            else:
                keywords = self.extract_keywords_generic(content, filepath)

            # Generate documentation
            docs_md = self.generate_docs_md(filepath, content, analysis)
            kw_md = self.generate_keywords_md(filepath, keywords)

            # Save documentation
            doc_dir = self.docs_dir / Path(filepath).parent
            doc_dir.mkdir(parents=True, exist_ok=True)

            filename = Path(filepath).name
            docs_path = doc_dir / f"{filename}_docs.md"
            kw_path = doc_dir / f"{filename}_kw.md"

            with open(docs_path, 'w', encoding='utf-8') as f:
                f.write(docs_md)

            with open(kw_path, 'w', encoding='utf-8') as f:
                f.write(kw_md)

            # Update stats
            self.stats['files_processed'] += 1
            self.stats['docs_created'] += 2
            self.stats['words_written'] += self.count_words(docs_md) + self.count_words(kw_md)
            self.stats['keywords_extracted'] += len(keywords)

            # Log progress
            self._log_progress(filepath, "PROCESSED", f"docs={len(docs_md)}, kw={len(keywords)}")
            self.processed_files.add(filepath)

            print(f"✓ Created docs for {filepath}")
            return True

        except Exception as e:
            error_msg = f"Error processing {filepath}: {str(e)}"
            print(f"✗ {error_msg}")
            self._log_progress(filepath, "ERROR", str(e))
            return False

def main():
    import json

    processor = FileDocProcessor("/home/user/databento-python")

    # Load manifest
    manifest_path = processor.docs_dir / "manifest.json"
    with open(manifest_path, 'r') as f:
        manifest = json.load(f)

    text_files = manifest['file_map']['text']

    print(f"\n{'='*70}")
    print(f"Starting file processing: {len(text_files)} files")
    print(f"{'='*70}\n")

    # Process all text files
    for i, filepath in enumerate(text_files, 1):
        print(f"\n[{i}/{len(text_files)}] ", end="")
        processor.process_file(filepath)

    print(f"\n{'='*70}")
    print("File Processing Complete!")
    print(f"{'='*70}")
    print(f"Files Processed: {processor.stats['files_processed']}")
    print(f"Docs Created: {processor.stats['docs_created']}")
    print(f"Words Written: {processor.stats['words_written']:,}")
    print(f"Keywords Extracted: {processor.stats['keywords_extracted']:,}")
    print(f"{'='*70}\n")

    return processor.stats

if __name__ == "__main__":
    stats = main()
