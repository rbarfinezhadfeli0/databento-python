# Documentation: tests/test_reference_adjustment.py
**File Path:** `tests/test_reference_adjustment.py`
**File Size:** 3997 bytes
**Lines of Code:** 147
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
- **Filename:** `test_reference_adjustment.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_reference_adjustment.py`
- **Total Lines:** 147
- **Code Lines:** 123
- **Number of Classes:** 0
- **Number of Functions:** 3
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path
from unittest.mock import MagicMock

import databento as db
import pytest
import requests
import zstandard
from databento.reference.client import Reference

from tests import TESTS_ROOT


@pytest.mark.parametrize(
    (
        "countries",
        "security_types",
        "expected_countries",
        "expected_security_types",
    ),
    [
        [
            None,
            None,
            None,
            None,
        ],
        [
            [],
            [],
            None,
            None,
        ],
        [
            "US",
            "EQS",
            "US",
            "EQS",
        ],
        [
            "US,CA",
            "EQS,ETF",
            "US,CA",
            "EQS,ETF",
        ],
        [
            ["US", "CA"],
            ["EQS", "ETF"],
            "US,CA",
            "EQS,ETF",
        ],
    ],
)
def test_adjustment_factors_get_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
    countries: Iterable[str] | str | None,
    security_types: Iterable[str] | str | None,
    expected_countries: str,
    expected_security_types: str,
) -> None:
    # Arrange
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(b'{"ex_date":"1970-01-01"}\n')
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", mock_post := MagicMock(return_value=mock_response))

    # Act
    reference_client.adjustment_factors.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
        countries=countries,
        security_types=security_types,
    )

    # Assert
    call = mock_post.call_args.kwargs
    assert (
        call["url"] == f"{reference_client.gateway}/v{db.API_VERSION}/adjustment_factors.get_range"
    )
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "start": "2024-01",
        "end": "2024-04",
        "symbols": "AAPL",
        "stype_in": "raw_symbol",
        "countries": expected_countries,
        "security_types": expected_security_types,
        "compression": "zstd",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_adjustment_factors_get_range_when_empty_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(b"")
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.adjustment_factors.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
    )

    # Assert
    assert df_raw.empty


def test_adjustment_factors_get_range_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    mock_response = MagicMock()
    data_path = Path(TESTS_ROOT) / "data" / "REFERENCE" / "test_data.adjustment-factors.jsonl"
    mock_response.content = zstandard.compress(data_path.read_bytes())
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.adjustment_factors.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
    )

    # Assert
    assert len(df_raw) == 2
    assert df_raw.index.name == "ex_date"

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (3):**
- `test_adjustment_factors_get_range_sends_expected_request`: Function definition
- `test_adjustment_factors_get_range_when_empty_response`: Function definition
- `test_adjustment_factors_get_range_response`: Function definition

**Dependencies:** 10 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from collections.abc import Iterable
from pathlib import Path
from unittest.mock import MagicMock
import databento as db
import pytest
import requests
import zstandard
from databento.reference.client import Reference
from tests import TESTS_ROOT
```

### Functions

#### 1. `test_adjustment_factors_get_range_sends_expected_request`

**Signature:**
```python
def test_adjustment_factors_get_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
    countries: Iterable[str] | str | None,
    security_types: Iterable[str] | str | None,
    expected_countries: str,
    expected_security_types: str,
) -> None
```

**Description:** Function `test_adjustment_factors_get_range_sends_expected_request` (no docstring provided)

#### 2. `test_adjustment_factors_get_range_when_empty_response`

**Signature:**
```python
def test_adjustment_factors_get_range_when_empty_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_adjustment_factors_get_range_when_empty_response` (no docstring provided)

#### 3. `test_adjustment_factors_get_range_response`

**Signature:**
```python
def test_adjustment_factors_get_range_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_adjustment_factors_get_range_response` (no docstring provided)


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses type hints for better code clarity


---
## Related Files
### Directly Related Files

- [databento/**/reference_adjustment.py](../../databento/**/reference_adjustment.py)
- [databento/reference/client.py](../../databento/reference/client.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **3 test functions**:

- `test_adjustment_factors_get_range_sends_expected_request`: 
- `test_adjustment_factors_get_range_when_empty_response`: 
- `test_adjustment_factors_get_range_response`: 

### Running Tests

```bash
# Run this specific test file
pytest tests/test_reference_adjustment.py

# Run with verbose output
pytest tests/test_reference_adjustment.py -v

# Run with coverage
pytest tests/test_reference_adjustment.py --cov
```


---
