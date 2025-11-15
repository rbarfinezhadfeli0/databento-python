# Documentation: tests/test_historical_timeseries.py
**File Path:** `tests/test_historical_timeseries.py`
**File Size:** 5510 bytes
**Lines of Code:** 183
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
- **Filename:** `test_historical_timeseries.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_timeseries.py`
- **Total Lines:** 183
- **Code Lines:** 148
- **Number of Classes:** 0
- **Number of Functions:** 6
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
from pathlib import Path
from typing import Callable
from unittest.mock import MagicMock

import databento as db
import pytest
import requests
from databento import DBNStore
from databento.common.error import BentoServerError
from databento.common.publishers import Dataset
from databento.historical.client import Historical
from databento_dbn import Schema


def test_get_range_given_invalid_schema_raises_error(
    historical_client: Historical,
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        historical_client.timeseries.get_range(
            dataset="GLBX.MDP3",
            symbols="ESH1",
            schema="ticks",  # <--- invalid
            start="2020-12-28",
            end="2020-12-28T23:00",
        )


def test_get_range_given_invalid_stype_in_raises_error(
    historical_client: Historical,
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        historical_client.timeseries.get_range(
            dataset="GLBX.MDP3",
            symbols="ESH1",
            schema="mbo",
            start="2020-12-28",
            end="2020-12-28T23:00",
            stype_in="zzz",  # <--- invalid
        )


def test_get_range_given_invalid_stype_out_raises_error(
    historical_client: Historical,
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        historical_client.timeseries.get_range(
            dataset="GLBX.MDP3",
            symbols="ESH1",
            schema="mbo",
            start="2020-12-28",
            end="2020-12-28T23:00",
            stype_out="zzz",  # <--- invalid
        )


def test_get_range_error_no_file_write(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    historical_client: Historical,
) -> None:
    # Arrange
    mocked_response = MagicMock()
    mocked_response.__enter__.return_value = MagicMock(
        status_code=500,
        json=MagicMock(
            return_value={},
        ),
    )
    monkeypatch.setattr(requests, "post", MagicMock(return_value=mocked_response))

    output_file = tmp_path / "output.dbn"

    # Act
    with pytest.raises(BentoServerError):
        historical_client.timeseries.get_range(
            dataset="GLBX.MDP3",
            symbols="ES.c.0",
            stype_in="continuous",
            schema="trades",
            start="2020-12-28T12:00",
            end="2020-12-29",
            path=output_file,
        )

    # Assert
    assert not output_file.exists()


def test_get_range_sends_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())
    stream_bytes = test_data(Dataset.GLBX_MDP3, Schema.TRADES)

    monkeypatch.setattr(
        DBNStore,
        "from_bytes",
        MagicMock(return_value=DBNStore.from_bytes(stream_bytes)),
    )

    # Act
    historical_client.timeseries.get_range(
        dataset="GLBX.MDP3",
        symbols="ES.c.0",
        stype_in="continuous",
        schema="trades",
        start="2020-12-28T12:00",
        end="2020-12-29",
    )

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/timeseries.get_range"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "start": "2020-12-28T12:00",
        "end": "2020-12-29",
        "symbols": "ES.c.0",
        "schema": "trades",
        "stype_in": "continuous",
        "stype_out": "instrument_id",
        "encoding": "dbn",
        "compression": "zstd",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_range_with_limit_sends_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    # Mock from_bytes with the definition stub
    stream_bytes = test_data(Dataset.GLBX_MDP3, Schema.TRADES)
    monkeypatch.setattr(
        DBNStore,
        "from_bytes",
        MagicMock(return_value=DBNStore.from_bytes(stream_bytes)),
    )

    # Act
    historical_client.timeseries.get_range(
        dataset="GLBX.MDP3",
        symbols="ESH1",
        schema="trades",
        start="2020-12-28T12:00",
        end="2020-12-29",
        limit=1000000,
    )

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/timeseries.get_range"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "start": "2020-12-28T12:00",
        "end": "2020-12-29",
        "limit": "1000000",
        "symbols": "ESH1",
        "schema": "trades",
        "stype_in": "raw_symbol",
        "stype_out": "instrument_id",
        "encoding": "dbn",
        "compression": "zstd",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (6):**
- `test_get_range_given_invalid_schema_raises_error`: Function definition
- `test_get_range_given_invalid_stype_in_raises_error`: Function definition
- `test_get_range_given_invalid_stype_out_raises_error`: Function definition
- `test_get_range_error_no_file_write`: Function definition
- `test_get_range_sends_expected_request`: Function definition
- `test_get_range_with_limit_sends_expected_request`: Function definition

**Dependencies:** 11 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from pathlib import Path
from typing import Callable
from unittest.mock import MagicMock
import databento as db
import pytest
import requests
from databento import DBNStore
from databento.common.error import BentoServerError
from databento.common.publishers import Dataset
from databento.historical.client import Historical
from databento_dbn import Schema
```

### Functions

#### 1. `test_get_range_given_invalid_schema_raises_error`

**Signature:**
```python
def test_get_range_given_invalid_schema_raises_error(
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_given_invalid_schema_raises_error` (no docstring provided)

#### 2. `test_get_range_given_invalid_stype_in_raises_error`

**Signature:**
```python
def test_get_range_given_invalid_stype_in_raises_error(
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_given_invalid_stype_in_raises_error` (no docstring provided)

#### 3. `test_get_range_given_invalid_stype_out_raises_error`

**Signature:**
```python
def test_get_range_given_invalid_stype_out_raises_error(
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_given_invalid_stype_out_raises_error` (no docstring provided)

#### 4. `test_get_range_error_no_file_write`

**Signature:**
```python
def test_get_range_error_no_file_write(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_error_no_file_write` (no docstring provided)

#### 5. `test_get_range_sends_expected_request`

**Signature:**
```python
def test_get_range_sends_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_sends_expected_request` (no docstring provided)

#### 6. `test_get_range_with_limit_sends_expected_request`

**Signature:**
```python
def test_get_range_with_limit_sends_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_range_with_limit_sends_expected_request` (no docstring provided)


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [databento/**/historical_timeseries.py](../../databento/**/historical_timeseries.py)
- [databento/common/error.py](../../databento/common/error.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/historical/client.py](../../databento/historical/client.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **6 test functions**:

- `test_get_range_given_invalid_schema_raises_error`: 
- `test_get_range_given_invalid_stype_in_raises_error`: 
- `test_get_range_given_invalid_stype_out_raises_error`: 
- `test_get_range_error_no_file_write`: 
- `test_get_range_sends_expected_request`: 
- `test_get_range_with_limit_sends_expected_request`: 

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_timeseries.py

# Run with verbose output
pytest tests/test_historical_timeseries.py -v

# Run with coverage
pytest tests/test_historical_timeseries.py --cov
```


---
