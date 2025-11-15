# Documentation: tests/test_historical_client.py
**File Path:** `tests/test_historical_client.py`
**File Size:** 5106 bytes
**Lines of Code:** 177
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
- **Filename:** `test_historical_client.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_client.py`
- **Total Lines:** 177
- **Code Lines:** 124
- **Number of Classes:** 0
- **Number of Functions:** 8
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
from __future__ import annotations

import pathlib
from typing import Callable
from unittest.mock import MagicMock

import databento as db
import pytest
import requests
from databento import DBNStore
from databento import Historical
from databento.common.enums import HistoricalGateway
from databento.common.publishers import Dataset
from databento_dbn import Schema


def test_key_returns_expected() -> None:
    # Arrange
    key = "DUMMY_API_KEY"

    # Act
    client = db.Historical(key=key)

    # Assert
    assert client.key == "DUMMY_API_KEY"


def test_default_host_returns_expected() -> None:
    # Arrange, Act
    historical_client = db.Historical(key="DUMMY_API_KEY")

    # Assert
    assert historical_client.gateway == "https://hist.databento.com"


@pytest.mark.parametrize(
    "gateway, expected",
    [
        [HistoricalGateway.BO1, "https://hist.databento.com"],
        ["bo1", "https://hist.databento.com"],
    ],
)
def test_gateway_nearest_and_bo1_map_to_hist_databento(
    gateway: HistoricalGateway | str,
    expected: str,
) -> None:
    # Arrange, Act
    client = db.Historical(key="DUMMY_API_KEY", gateway=gateway)

    # Assert
    assert client.gateway == expected


def test_custom_gateway_returns_expected() -> None:
    # Arrange
    ny4_gateway = "ny4.databento.com"

    # Act
    client = db.Historical(key="DUMMY_API_KEY", gateway=ny4_gateway)

    # Assert
    assert client.gateway == "https://ny4.databento.com"


@pytest.mark.parametrize(
    "gateway",
    [
        "//",
        "",
    ],
)
def test_custom_gateway_error(
    gateway: str,
) -> None:
    """
    Test that setting a custom gateway to an invalid url raises an exception.
    """
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        db.Historical(key="DUMMY_API_KEY", gateway=gateway)


@pytest.mark.parametrize(
    "gateway, expected",
    [
        ["hist.databento.com", "https://hist.databento.com"],
        ["http://hist.databento.com", "https://hist.databento.com"],
    ],
)
def test_custom_gateway_force_https(
    gateway: str,
    expected: str,
) -> None:
    """
    Test that custom gateways are forced to the https scheme.
    """
    # Arrange, Act
    client = db.Historical(key="DUMMY_API_KEY", gateway=gateway)

    # Assert
    assert client.gateway == expected


def test_re_request_symbology_makes_expected_request(
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    bento = DBNStore.from_file(path=test_data_path(Dataset.GLBX_MDP3, Schema.MBO))

    # Act
    bento.request_symbology(historical_client)

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/symbology.resolve"
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "symbols": "ESH1",
        "stype_in": "raw_symbol",
        "stype_out": "instrument_id",
        "start_date": "2020-12-28",
        "end_date": "2020-12-29",
    }
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_request_full_definitions_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    # Create an MBO bento
    bento = DBNStore.from_file(path=test_data_path(Dataset.GLBX_MDP3, Schema.MBO))

    # Mock from_bytes with the definition stub
    stream_bytes = test_data(Dataset.GLBX_MDP3, Schema.DEFINITION)
    monkeypatch.setattr(
        DBNStore,
        "from_bytes",
        MagicMock(return_value=DBNStore.from_bytes(stream_bytes)),
    )

    # Act
    definition_bento = bento.request_full_definitions(historical_client)

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/timeseries.get_range"
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "start": "2020-12-28T00:00:00+00:00",
        "end": "2020-12-29T00:00:00+00:00",
        "symbols": "ESH1",
        "schema": "definition",
        "stype_in": "raw_symbol",
        "stype_out": "instrument_id",
        "encoding": "dbn",
        "compression": "zstd",
    }
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)
    assert len(stream_bytes) == definition_bento.nbytes

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (8):**
- `test_key_returns_expected`: Function definition
- `test_default_host_returns_expected`: Function definition
- `test_gateway_nearest_and_bo1_map_to_hist_databento`: Function definition
- `test_custom_gateway_returns_expected`: Function definition
- `test_custom_gateway_error`: Test that setting a custom gateway to an invalid url raises an exception.
- `test_custom_gateway_force_https`: Test that custom gateways are forced to the https scheme.
- `test_re_request_symbology_makes_expected_request`: Function definition
- `test_request_full_definitions_expected_request`: Function definition

**Dependencies:** 12 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
import pathlib
from typing import Callable
from unittest.mock import MagicMock
import databento as db
import pytest
import requests
from databento import DBNStore
from databento import Historical
from databento.common.enums import HistoricalGateway
from databento.common.publishers import Dataset
from databento_dbn import Schema
```

### Functions

#### 1. `test_key_returns_expected`

**Signature:**
```python
def test_key_returns_expected() -> None
```

**Description:** Function `test_key_returns_expected` (no docstring provided)

#### 2. `test_default_host_returns_expected`

**Signature:**
```python
def test_default_host_returns_expected() -> None
```

**Description:** Function `test_default_host_returns_expected` (no docstring provided)

#### 3. `test_gateway_nearest_and_bo1_map_to_hist_databento`

**Signature:**
```python
def test_gateway_nearest_and_bo1_map_to_hist_databento(
    gateway: HistoricalGateway | str,
    expected: str,
) -> None
```

**Description:** Function `test_gateway_nearest_and_bo1_map_to_hist_databento` (no docstring provided)

#### 4. `test_custom_gateway_returns_expected`

**Signature:**
```python
def test_custom_gateway_returns_expected() -> None
```

**Description:** Function `test_custom_gateway_returns_expected` (no docstring provided)

#### 5. `test_custom_gateway_error`

**Signature:**
```python
def test_custom_gateway_error(
    gateway: str,
) -> None
```

**Description:**
Test that setting a custom gateway to an invalid url raises an exception.

#### 6. `test_custom_gateway_force_https`

**Signature:**
```python
def test_custom_gateway_force_https(
    gateway: str,
    expected: str,
) -> None
```

**Description:**
Test that custom gateways are forced to the https scheme.

#### 7. `test_re_request_symbology_makes_expected_request`

**Signature:**
```python
def test_re_request_symbology_makes_expected_request(
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_re_request_symbology_makes_expected_request` (no docstring provided)

#### 8. `test_request_full_definitions_expected_request`

**Signature:**
```python
def test_request_full_definitions_expected_request(
    test_data: Callable[[Dataset, Schema], bytes],
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_request_full_definitions_expected_request` (no docstring provided)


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

- [databento/**/historical_client.py](../../databento/**/historical_client.py)
- [databento/common/enums.py](../../databento/common/enums.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **8 test functions**:

- `test_key_returns_expected`: 
- `test_default_host_returns_expected`: 
- `test_gateway_nearest_and_bo1_map_to_hist_databento`: 
- `test_custom_gateway_returns_expected`: 
- `test_custom_gateway_error`: Test that setting a custom gateway to an invalid url raises an exception.
- `test_custom_gateway_force_https`: Test that custom gateways are forced to the https scheme.
- `test_re_request_symbology_makes_expected_request`: 
- `test_request_full_definitions_expected_request`: 

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_client.py

# Run with verbose output
pytest tests/test_historical_client.py -v

# Run with coverage
pytest tests/test_historical_client.py --cov
```


---
