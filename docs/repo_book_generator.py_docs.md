# Documentation: repo_book_generator.py
**File Path:** `repo_book_generator.py`
**File Size:** 6563 bytes
**Lines of Code:** 186
**Last Analyzed:** 2025-11-15 12:53:42

---
## Table of Contents
1. [File Metadata](#file-metadata)
2. [Original Source Code](#original-source-code)
3. [High-Level Overview](#high-level-overview)
4. [Detailed Walkthrough](#detailed-walkthrough)
5. [Usage Examples](#usage-examples)
6. [Performance & Security Notes](#performance--security-notes)
7. [Related Files](#related-files)
8. [Testing](#testing)

---
## File Metadata
- **Filename:** `repo_book_generator.py`
- **Extension:** `.py`
- **Directory:** `.`
- **Relative Path:** `repo_book_generator.py`
- **Total Lines:** 186
- **Code Lines:** 158
- **Number of Classes:** 1
- **Number of Functions:** 9
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
#!/usr/bin/env python3
"""
Repository Book Generator - World's Best Repo Documentation Builder
This script generates comprehensive documentation for the databento-python repository.
"""

import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Tuple
import re

class RepoBookGenerator:
    def __init__(self, repo_root: str, docs_dir: str = "docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.commit_sha = self._get_commit_sha()
        self.files_scanned = 0
        self.docs_created = 0
        self.words_estimated = 0
        self.bytes_written = 0
        self.errors = []
        self.file_map = {}
        self.binary_extensions = {
            '.pyc', '.pyo', '.so', '.dylib', '.dll', '.exe', '.bin',
            '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.ico', '.svg',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz', '.zst',
            '.mp3', '.mp4', '.avi', '.mov', '.wav',
            '.dbn', '.parquet', '.arrow'
        }
        self.skip_patterns = {
            '__pycache__', '.git', '.pytest_cache', '.mypy_cache',
            'node_modules', '.venv', 'venv', 'env',
            '.egg-info', 'dist', 'build', '.tox'
        }

    def _get_commit_sha(self) -> str:
        """Get current git commit SHA."""
        try:
            import subprocess
            result = subprocess.run(
                ['git', 'rev-parse', 'HEAD'],
                cwd=self.repo_root,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except Exception as e:
            return f"unknown_{hashlib.sha256(str(datetime.now()).encode()).hexdigest()[:16]}"

    def should_skip(self, path: Path) -> bool:
        """Check if path should be skipped."""
        parts = path.relative_to(self.repo_root).parts
        for pattern in self.skip_patterns:
            if pattern in parts:
                return True
        if str(path.relative_to(self.repo_root)).startswith('docs/'):
            return True
        return False

    def is_binary(self, path: Path) -> bool:
        """Check if file is binary."""
        if path.suffix.lower() in self.binary_extensions:
            return True
        try:
            with open(path, 'rb') as f:
                chunk = f.read(8192)
                if b'\x00' in chunk:
                    return True
        except Exception:
            return True
        return False

    def classify_file(self, path: Path) -> str:
        """Classify file as text, binary, or large."""
        if self.is_binary(path):
            return 'binary'
        try:
            size = path.stat().st_size
            if size > 100 * 1024 * 1024:  # 100MB
                return 'very_large'
            return 'text'
        except Exception:
            return 'error'

    def scan_repository(self) -> Dict:
        """Scan repository and build file map."""
        print("Scanning repository...")
        file_map = {
            'text': [],
            'binary': [],
            'very_large': [],
            'error': []
        }

        for path in self.repo_root.rglob('*'):
            if not path.is_file():
                continue
            if self.should_skip(path):
                continue

            rel_path = str(path.relative_to(self.repo_root))
            classification = self.classify_file(path)
            file_map[classification].append(rel_path)
            self.files_scanned += 1

        self.file_map = file_map
        print(f"Scanned {self.files_scanned} files:")
        print(f"  - Text: {len(file_map['text'])}")
        print(f"  - Binary: {len(file_map['binary'])}")
        print(f"  - Very Large: {len(file_map['very_large'])}")
        print(f"  - Errors: {len(file_map['error'])}")

        return file_map

    def create_initial_manifest(self) -> None:
        """Create initial manifest.json."""
        manifest = {
            "repo_name": "databento-python",
            "repo_source": str(self.repo_root),
            "repo_fingerprint": self.commit_sha,
            "generator_version": "1.0.0",
            "timestamp_start": datetime.now().isoformat(),
            "timestamp_end": None,
            "files_scanned": self.files_scanned,
            "docs_created": self.docs_created,
            "words_estimated": self.words_estimated,
            "bytes_written": self.bytes_written,
            "file_map": self.file_map,
            "checksums": {}
        }

        manifest_path = self.docs_dir / "manifest.json"
        self.docs_dir.mkdir(parents=True, exist_ok=True)

        with open(manifest_path, 'w') as f:
            json.dump(manifest, f, indent=2)

        print(f"Created manifest at {manifest_path}")

    def extract_python_info(self, content: str, filepath: str) -> Dict:
        """Extract Python-specific information from content."""
        info = {
            'imports': [],
            'classes': [],
            'functions': [],
            'constants': [],
            'docstrings': []
        }

        # Extract imports
        import_pattern = r'^(?:from\s+[\w.]+\s+)?import\s+[\w.,\s()]+$'
        for match in re.finditer(import_pattern, content, re.MULTILINE):
            info['imports'].append(match.group(0).strip())

        # Extract class definitions
        class_pattern = r'^class\s+(\w+)(?:\([^)]*\))?:'
        for match in re.finditer(class_pattern, content, re.MULTILINE):
            info['classes'].append(match.group(1))

        # Extract function definitions
        func_pattern = r'^(?:async\s+)?def\s+(\w+)\s*\('
        for match in re.finditer(func_pattern, content, re.MULTILINE):
            info['functions'].append(match.group(1))

        # Extract constants (uppercase variables)
        const_pattern = r'^([A-Z_][A-Z0-9_]*)\s*='
        for match in re.finditer(const_pattern, content, re.MULTILINE):
            info['constants'].append(match.group(1))

        return info

    def get_file_list_json(self) -> str:
        """Get file map as formatted JSON string."""
        return json.dumps(self.file_map, indent=2)

if __name__ == "__main__":
    generator = RepoBookGenerator("/home/user/databento-python")
    file_map = generator.scan_repository()
    generator.create_initial_manifest()
    print("\nFile map created. Ready for per-file processing.")
    print(f"\nFiles to process: {len(file_map['text'])} text files")

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (1):**
- `RepoBookGenerator`: Class definition

**Functions (9):**
- `__init__`: Function definition
- `_get_commit_sha`: Get current git commit SHA.
- `should_skip`: Check if path should be skipped.
- `is_binary`: Check if file is binary.
- `classify_file`: Classify file as text, binary, or large.
- `scan_repository`: Scan repository and build file map.
- `create_initial_manifest`: Create initial manifest.json.
- `extract_python_info`: Extract Python-specific information from content.
- `get_file_list_json`: Get file map as formatted JSON string.

**Dependencies:** 8 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Tuple
import re
```

### Classes

#### 1. `RepoBookGenerator`

**Description:** Class `RepoBookGenerator` (no docstring provided)

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(self, repo_root: str, docs_dir: str = "docs")
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `_get_commit_sha`

**Signature:**
```python
def _get_commit_sha(self) -> str
```

**Description:**
Get current git commit SHA.

#### 3. `should_skip`

**Signature:**
```python
def should_skip(self, path: Path) -> bool
```

**Description:**
Check if path should be skipped.

#### 4. `is_binary`

**Signature:**
```python
def is_binary(self, path: Path) -> bool
```

**Description:**
Check if file is binary.

#### 5. `classify_file`

**Signature:**
```python
def classify_file(self, path: Path) -> str
```

**Description:**
Classify file as text, binary, or large.

#### 6. `scan_repository`

**Signature:**
```python
def scan_repository(self) -> Dict
```

**Description:**
Scan repository and build file map.

#### 7. `create_initial_manifest`

**Signature:**
```python
def create_initial_manifest(self) -> None
```

**Description:**
Create initial manifest.json.

#### 8. `extract_python_info`

**Signature:**
```python
def extract_python_info(self, content: str, filepath: str) -> Dict
```

**Description:**
Extract Python-specific information from content.

#### 9. `get_file_list_json`

**Signature:**
```python
def get_file_list_json(self) -> str
```

**Description:**
Get file map as formatted JSON string.


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [tests/**/test_repo_book_generator.py](../../tests/**/test_repo_book_generator.py)

### Folder Context

This file is part of the `.` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_repo_book_generator.py`
- `tests/**/test_*repo_book_generator*.py`

Run all tests:
```bash
pytest
```


---
