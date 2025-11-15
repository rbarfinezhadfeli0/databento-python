# Documentation: databento/common/error.py
**File Path:** `databento/common/error.py`
**File Size:** 3477 bytes
**Lines of Code:** 129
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
- **Filename:** `error.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/error.py`
- **Total Lines:** 129
- **Code Lines:** 106
- **Number of Classes:** 6
- **Number of Functions:** 5
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

from collections.abc import Mapping
from typing import Any


class BentoError(Exception):
    """
    Represents a Databento specific error.
    """


class BentoHttpError(BentoError):
    """
    Represents a Databento specific HTTP error.
    """

    def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None:
        super().__init__(message)

        if http_body and isinstance(http_body, bytes):
            try:
                http_body = http_body.decode("utf-8")
            except UnicodeDecodeError:
                http_body = (
                    "<Could not decode body as utf-8. Please report to support@databento.com>"
                )

        self.http_status = http_status
        self.http_body = http_body
        self.json_body = json_body

        try:
            json_message = self.json_body["detail"]["message"]
            json_case = self.json_body["detail"]["case"]
            json_docs = self.json_body["detail"]["docs"]
        except (TypeError, KeyError):
            self.message = message
        else:
            composed_message = [
                json_case,
                json_message,
            ]
            if json_docs:
                composed_message.append(f"documentation: {json_docs}")

            self.message = "\n".join(composed_message)

        self.headers = headers or {}
        self.request_id = self.headers.get("request-id", None)

    def __str__(self) -> str:
        msg = self.message or "<empty message>"
        msg = f"{self.http_status} {msg}"
        if self.request_id is not None:
            return f"Request {self.request_id}: {msg}"
        else:
            return msg

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"request_id={self.request_id}, "
            f"http_status={self.http_status}, "
            f"message={self.message})"
        )


class BentoServerError(BentoHttpError):
    """
    Represents a Databento specific server side 500 series HTTP error.
    """

    def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None:
        super().__init__(
            http_status=http_status,
            http_body=http_body,
            json_body=json_body,
            message=message,
            headers=headers,
        )


class BentoClientError(BentoHttpError):
    """
    Represents a Databento specific client side 400 series HTTP error.
    """

    def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None:
        super().__init__(
            http_status=http_status,
            http_body=http_body,
            json_body=json_body,
            message=message,
            headers=headers,
        )


class BentoWarning(Warning):
    """
    Represents a Databento specific warning.
    """


class BentoDeprecationWarning(BentoWarning):
    """
    Represents a Databento deprecation warning.
    """

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (6):**
- `BentoError`: Represents a Databento specific error.
- `BentoHttpError`: Represents a Databento specific HTTP error.
- `BentoServerError`: Represents a Databento specific server side 500 series HTTP error.
- `BentoClientError`: Represents a Databento specific client side 400 series HTTP error.
- `BentoWarning`: Represents a Databento specific warning.
- `BentoDeprecationWarning`: Represents a Databento deprecation warning.

**Functions (5):**
- `__init__`: Function definition
- `__str__`: Function definition
- `__repr__`: Function definition
- `__init__`: Function definition
- `__init__`: Function definition

**Dependencies:** 3 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from collections.abc import Mapping
from typing import Any
```

### Classes

#### 1. `BentoError`

**Description:**
Represents a Databento specific error.

#### 2. `BentoHttpError`

**Description:**
Represents a Databento specific HTTP error.

#### 3. `BentoServerError`

**Description:**
Represents a Databento specific server side 500 series HTTP error.

#### 4. `BentoClientError`

**Description:**
Represents a Databento specific client side 400 series HTTP error.

#### 5. `BentoWarning`

**Description:**
Represents a Databento specific warning.

#### 6. `BentoDeprecationWarning`

**Description:**
Represents a Databento deprecation warning.

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `__str__`

**Signature:**
```python
def __str__(self) -> str
```

**Description:** Function `__str__` (no docstring provided)

#### 3. `__repr__`

**Signature:**
```python
def __repr__(self) -> str
```

**Description:** Function `__repr__` (no docstring provided)

#### 4. `__init__`

**Signature:**
```python
def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None
```

**Description:** Function `__init__` (no docstring provided)

#### 5. `__init__`

**Signature:**
```python
def __init__(
        self,
        http_status: int,
        http_body: bytes | str | None = None,
        json_body: dict[str, Any] | None = None,
        message: str | None = None,
        headers: Mapping[str, Any] | None = None,
    ) -> None
```

**Description:** Function `__init__` (no docstring provided)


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

- [tests/**/test_error.py](../../tests/**/test_error.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_error.py`
- `tests/**/test_*error*.py`

Run all tests:
```bash
pytest
```


---
