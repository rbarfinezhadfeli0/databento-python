# Documentation: tests/test_historical_error.py
**File Path:** `tests/test_historical_error.py`
**File Size:** 2755 bytes
**Lines of Code:** 101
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
- **Filename:** `test_historical_error.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_error.py`
- **Total Lines:** 101
- **Code Lines:** 78
- **Number of Classes:** 0
- **Number of Functions:** 4
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** Yes
- **Is Test File:** Yes

---
## Original Source Code
```py
from unittest.mock import AsyncMock
from unittest.mock import MagicMock

import aiohttp
import pytest
import requests
from databento.common.error import BentoClientError
from databento.common.error import BentoServerError
from databento.common.http import check_http_error
from databento.common.http import check_http_error_async


@pytest.mark.parametrize(
    "status_code, expected_exception, message",
    [
        pytest.param(404, BentoClientError, r"", id="404"),
        pytest.param(408, BentoClientError, r"timed out.$", id="408"),
        pytest.param(500, BentoServerError, r"", id="500"),
        pytest.param(504, BentoServerError, r"timed out.$", id="504"),
    ],
)
def test_check_http_status(
    status_code: int,
    expected_exception: type[Exception],
    message: str,
) -> None:
    """
    Test that responses with the given status code raise the expected
    exception.
    """
    # Arrange
    response = requests.Response()
    response.status_code = status_code

    # Act, Assert
    with pytest.raises(expected_exception) as exc:
        check_http_error(response)

    exc.match(message)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "status_code, expected_exception, message",
    [
        pytest.param(404, BentoClientError, r"", id="404"),
        pytest.param(408, BentoClientError, r"timed out.$", id="408"),
        pytest.param(500, BentoServerError, r"", id="500"),
        pytest.param(504, BentoServerError, r"timed out.$", id="504"),
    ],
)
async def test_check_http_status_async(
    status_code: int,
    expected_exception: type[Exception],
    message: str,
) -> None:
    """
    Test that responses with the given status code raise the expected
    exception.
    """
    # Arrange
    response = MagicMock(
        spec=aiohttp.ClientResponse,
        status=status_code,
        json=AsyncMock(return_value={}),
    )

    # Act, Assert
    with pytest.raises(expected_exception) as exc:
        await check_http_error_async(response)

    exc.match(message)


def test_client_error_str_and_repr() -> None:
    # Arrange, Act
    error = BentoClientError(
        http_status=400,
        http_body=None,
        message="Bad Request",
    )

    # Assert
    assert str(error) == "400 Bad Request"
    assert repr(error) == "BentoClientError(request_id=None, http_status=400, message=Bad Request)"


def test_server_error_str_and_repr() -> None:
    # Arrange, Act
    error = BentoServerError(
        http_status=500,
        http_body=None,
        message="Internal Server Error",
    )

    # Assert
    assert str(error) == "500 Internal Server Error"
    assert (
        repr(error)
        == "BentoServerError(request_id=None, http_status=500, message=Internal Server Error)"
    )

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (4):**
- `test_check_http_status`: Test that responses with the given status code raise the expected
    exception.
- `test_client_error_str_and_repr`: Function definition
- `test_server_error_str_and_repr`: Function definition
- `(async) test_check_http_status_async`: Test that responses with the given status code raise the expected
    exception.

**Dependencies:** 9 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from unittest.mock import AsyncMock
from unittest.mock import MagicMock
import aiohttp
import pytest
import requests
from databento.common.error import BentoClientError
from databento.common.error import BentoServerError
from databento.common.http import check_http_error
from databento.common.http import check_http_error_async
```

### Functions

#### 1. `test_check_http_status`

**Signature:**
```python
def test_check_http_status(
    status_code: int,
    expected_exception: type[Exception],
    message: str,
) -> None
```

**Description:**
Test that responses with the given status code raise the expected
    exception.

#### 2. `test_client_error_str_and_repr`

**Signature:**
```python
def test_client_error_str_and_repr() -> None
```

**Description:** Function `test_client_error_str_and_repr` (no docstring provided)

#### 3. `test_server_error_str_and_repr`

**Signature:**
```python
def test_server_error_str_and_repr() -> None
```

**Description:** Function `test_server_error_str_and_repr` (no docstring provided)

#### 4. `test_check_http_status_async` (async)

**Signature:**
```python
async def test_check_http_status_async(
    status_code: int,
    expected_exception: type[Exception],
    message: str,
) -> None
```

**Description:**
Test that responses with the given status code raise the expected
    exception.


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity


---
## Related Files
### Directly Related Files

- [databento/**/historical_error.py](../../databento/**/historical_error.py)
- [databento/common/error.py](../../databento/common/error.py)
- [databento/common/http.py](../../databento/common/http.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **4 test functions**:

- `test_check_http_status`: Test that responses with the given status code raise the expected
    exception.
- `test_client_error_str_and_repr`: 
- `test_server_error_str_and_repr`: 
- `test_check_http_status_async`: Test that responses with the given status code raise the expected
    exception.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_error.py

# Run with verbose output
pytest tests/test_historical_error.py -v

# Run with coverage
pytest tests/test_historical_error.py --cov
```


---
