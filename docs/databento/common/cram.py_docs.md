# Documentation: databento/common/cram.py
**File Path:** `databento/common/cram.py`
**File Size:** 1442 bytes
**Lines of Code:** 64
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
- **Filename:** `cram.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/cram.py`
- **Total Lines:** 64
- **Code Lines:** 51
- **Number of Classes:** 0
- **Number of Functions:** 1
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
"""
Functions for handling challenge-response authentication.
"""

import argparse
import hashlib
import os
import sys
from typing import Final


BUCKET_ID_LENGTH: Final = 5


def get_challenge_response(challenge: str, key: str) -> str:
    """
    Return the response for a given challenge-response authentication mechanism
    (CRAM) code provided by a Databento service.

    A valid API key is hashed with the challenge string.

    Parameters
    ----------
    challenge : str
        The CRAM challenge string.
    key : str
        The user API key for authentication.

    Returns
    -------
    str

    """
    bucket_id = key[-BUCKET_ID_LENGTH:]
    sha = hashlib.sha256(f"{challenge}|{key}".encode()).hexdigest()
    return f"{sha}-{bucket_id}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Script for computing a CRAM response.",
    )
    parser.add_argument(
        "challenge",
        help="The CRAM challenge string",
    )
    parser.add_argument(
        "key",
        nargs="?",
        default=os.environ.get("DATABENTO_API_KEY"),
        help="An API key; defaults to the value of DATABENTO_API_KEY if set",
    )
    arguments = parser.parse_args(sys.argv[1:])

    if arguments.key is None:
        parser.print_usage()
        exit(1)

    print(
        get_challenge_response(
            challenge=arguments.challenge,
            key=arguments.key,
        ),
    )

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (1):**
- `get_challenge_response`: Return the response for a given challenge-response authentication mechanism
    (CRAM) code provided

**Dependencies:** 5 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import argparse
import hashlib
import os
import sys
from typing import Final
```

### Functions

#### 1. `get_challenge_response`

**Signature:**
```python
def get_challenge_response(challenge: str, key: str) -> str
```

**Description:**
Return the response for a given challenge-response authentication mechanism
    (CRAM) code provided by a Databento service.

    A valid API key is hashed with the challenge string.

    Parameters
    ----------
    challenge : str
        The CRAM challenge string.
    key : str
        The user API key for authentication.

    Returns
    -------
    str


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [tests/**/test_cram.py](../../tests/**/test_cram.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_cram.py`
- `tests/**/test_*cram*.py`

Run all tests:
```bash
pytest
```


---
