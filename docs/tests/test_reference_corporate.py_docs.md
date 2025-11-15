# Documentation: tests/test_reference_corporate.py
**File Path:** `tests/test_reference_corporate.py`
**File Size:** 7392 bytes
**Lines of Code:** 259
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
- **Filename:** `test_reference_corporate.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_reference_corporate.py`
- **Total Lines:** 259
- **Code Lines:** 211
- **Number of Classes:** 0
- **Number of Functions:** 6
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
import pandas as pd
import pytest
import requests
import zstandard
from databento.reference.client import Reference

from tests import TESTS_ROOT


@pytest.mark.parametrize(
    (
        "events",
        "countries",
        "security_types",
        "expected_events",
        "expected_countries",
        "expected_security_types",
    ),
    [
        [
            None,
            None,
            None,
            None,
            None,
            None,
        ],
        [
            [],
            [],
            [],
            None,
            None,
            None,
        ],
        [
            "DIV",
            "US",
            "EQS",
            "DIV",
            "US",
            "EQS",
        ],
        [
            "DIV,LIQ",
            "US,CA",
            "EQS,ETF",
            "DIV,LIQ",
            "US,CA",
            "EQS,ETF",
        ],
        [
            ["DIV", "LIQ"],
            ["US", "CA"],
            ["EQS", "ETF"],
            "DIV,LIQ",
            "US,CA",
            "EQS,ETF",
        ],
    ],
)
def test_corporate_actions_get_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
    events: Iterable[str] | str | None,
    countries: Iterable[str] | str | None,
    security_types: Iterable[str] | str | None,
    expected_events: str,
    expected_countries: str,
    expected_security_types: str,
) -> None:
    # Arrange
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(b"{}")
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", mock_post := MagicMock(return_value=mock_response))

    # Act
    reference_client.corporate_actions.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
        events=events,
        countries=countries,
        security_types=security_types,
    )

    # Assert
    call = mock_post.call_args.kwargs
    assert (
        call["url"] == f"{reference_client.gateway}/v{db.API_VERSION}/corporate_actions.get_range"
    )
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "start": "2024-01",
        "end": "2024-04",
        "index": "event_date",
        "symbols": "AAPL",
        "stype_in": "raw_symbol",
        "events": expected_events,
        "countries": expected_countries,
        "security_types": expected_security_types,
        "compression": "zstd",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_corporate_actions_get_range_when_empty_response(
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
    df_raw = reference_client.corporate_actions.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
    )

    # Assert
    assert df_raw.empty


def test_corporate_actions_get_range_response_parsing_as_pit(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    data_path = Path(TESTS_ROOT) / "data" / "REFERENCE" / "test_data.corporate-actions.jsonl"
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(data_path.read_bytes())
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.corporate_actions.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
        pit=True,
    )

    # Assert
    assert len(df_raw) == 2
    assert df_raw.index.name == "event_date"
    assert df_raw.index.dtype == "O"
    assert df_raw.index.is_monotonic_increasing
    # Assert the columns were dropped
    for col in ["date_info", "rate_info", "event_info"]:
        assert col not in df_raw.columns


def test_corporate_actions_get_range_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    data_path = Path(TESTS_ROOT) / "data" / "REFERENCE" / "test_data.corporate-actions-pit.jsonl"
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(data_path.read_bytes())
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.corporate_actions.get_range(
        symbols="AAPL",
        index="ts_record",
        start="2024-01",
        end="2024-04",
        pit=False,
    )

    # Assert
    assert len(df_raw) == 1
    assert df_raw.index[0] == pd.Timestamp("2023-11-01 00:00:00", tz="UTC")


def test_corporate_actions_get_range_with_ts_record_index(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    data_path = Path(TESTS_ROOT) / "data" / "REFERENCE" / "test_data.corporate-actions.jsonl"
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(data_path.read_bytes())
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.corporate_actions.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        index="ts_record",
        start="2024-01",
        end="2024-04",
    )

    expected_index = pd.DatetimeIndex(
        [
            "2023-10-10 04:37:14+00:00",
            "2023-10-10 04:37:14+00:00",
        ],
        name="ts_record",
    )

    # Assert
    assert len(df_raw) == 2
    assert df_raw.index.equals(expected_index)


def test_corporate_actions_get_range_without_flattening(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None:
    # Arrange
    data_path = Path(TESTS_ROOT) / "data" / "REFERENCE" / "test_data.corporate-actions.jsonl"
    mock_response = MagicMock()
    mock_response.content = zstandard.compress(data_path.read_bytes())
    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__ = MagicMock()
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mock_response))

    # Act
    df_raw = reference_client.corporate_actions.get_range(
        symbols="AAPL",
        stype_in="raw_symbol",
        start="2024-01",
        end="2024-04",
        flatten=False,
    )

    # Assert
    assert len(df_raw) == 2
    # Assert the columns were retained
    for col in ["date_info", "rate_info", "event_info"]:
        assert col in df_raw.columns

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (6):**
- `test_corporate_actions_get_range_sends_expected_request`: Function definition
- `test_corporate_actions_get_range_when_empty_response`: Function definition
- `test_corporate_actions_get_range_response_parsing_as_pit`: Function definition
- `test_corporate_actions_get_range_response`: Function definition
- `test_corporate_actions_get_range_with_ts_record_index`: Function definition
- `test_corporate_actions_get_range_without_flattening`: Function definition

**Dependencies:** 11 import statements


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
import pandas as pd
import pytest
import requests
import zstandard
from databento.reference.client import Reference
from tests import TESTS_ROOT
```

### Functions

#### 1. `test_corporate_actions_get_range_sends_expected_request`

**Signature:**
```python
def test_corporate_actions_get_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
    events: Iterable[str] | str | None,
    countries: Iterable[str] | str | None,
    security_types: Iterable[str] | str | None,
    expected_events: str,
    expected_countries: str,
    expected_security_types: str,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_sends_expected_request` (no docstring provided)

#### 2. `test_corporate_actions_get_range_when_empty_response`

**Signature:**
```python
def test_corporate_actions_get_range_when_empty_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_when_empty_response` (no docstring provided)

#### 3. `test_corporate_actions_get_range_response_parsing_as_pit`

**Signature:**
```python
def test_corporate_actions_get_range_response_parsing_as_pit(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_response_parsing_as_pit` (no docstring provided)

#### 4. `test_corporate_actions_get_range_response`

**Signature:**
```python
def test_corporate_actions_get_range_response(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_response` (no docstring provided)

#### 5. `test_corporate_actions_get_range_with_ts_record_index`

**Signature:**
```python
def test_corporate_actions_get_range_with_ts_record_index(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_with_ts_record_index` (no docstring provided)

#### 6. `test_corporate_actions_get_range_without_flattening`

**Signature:**
```python
def test_corporate_actions_get_range_without_flattening(
    monkeypatch: pytest.MonkeyPatch,
    reference_client: Reference,
) -> None
```

**Description:** Function `test_corporate_actions_get_range_without_flattening` (no docstring provided)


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

- [databento/**/reference_corporate.py](../../databento/**/reference_corporate.py)
- [databento/reference/client.py](../../databento/reference/client.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **6 test functions**:

- `test_corporate_actions_get_range_sends_expected_request`: 
- `test_corporate_actions_get_range_when_empty_response`: 
- `test_corporate_actions_get_range_response_parsing_as_pit`: 
- `test_corporate_actions_get_range_response`: 
- `test_corporate_actions_get_range_with_ts_record_index`: 
- `test_corporate_actions_get_range_without_flattening`: 

### Running Tests

```bash
# Run this specific test file
pytest tests/test_reference_corporate.py

# Run with verbose output
pytest tests/test_reference_corporate.py -v

# Run with coverage
pytest tests/test_reference_corporate.py --cov
```


---
