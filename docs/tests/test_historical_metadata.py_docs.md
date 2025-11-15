# Documentation: tests/test_historical_metadata.py
**File Path:** `tests/test_historical_metadata.py`
**File Size:** 10106 bytes
**Lines of Code:** 299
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
- **Filename:** `test_historical_metadata.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_metadata.py`
- **Total Lines:** 299
- **Code Lines:** 227
- **Number of Classes:** 0
- **Number of Functions:** 10
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
from __future__ import annotations

from unittest.mock import MagicMock

import databento as db
import pytest
import requests
from databento.common.publishers import Dataset
from databento.historical.client import Historical


def test_list_publishers_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.list_publishers()

    # Assert
    call = mocked_get.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.list_publishers"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_list_datasets_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.list_datasets(
        start_date="2018-01-01",
        end_date="2020-01-01",
    )

    # Assert
    call = mocked_get.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.list_datasets"
    assert ("start_date", "2018-01-01") in call["params"]
    assert ("end_date", "2020-01-01") in call["params"]
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_list_schemas_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.list_schemas(dataset="GLBX.MDP3")

    # Assert
    call = mocked_get.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.list_schemas"
    assert ("dataset", "GLBX.MDP3") in call["params"]
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_list_fields_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.list_fields(
        schema="mbo",
        encoding="dbn",
    )

    # Assert
    call = mocked_get.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.list_fields"
    assert ("schema", "mbo") in call["params"]
    assert ("encoding", "dbn") in call["params"]
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


@pytest.mark.parametrize(
    "dataset",
    [
        "GLBX.MDP3",
        Dataset.GLBX_MDP3,
    ],
)
def test_list_unit_price_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
    dataset: Dataset | str,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.list_unit_prices(dataset=dataset)

    # Assert
    call = mocked_get.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.list_unit_prices"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["params"] == [
        ("dataset", "GLBX.MDP3"),
    ]
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_dataset_condition_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.get_dataset_condition(
        dataset="GLBX.MDP3",
        start_date="2018-01-01",
        end_date="2020-01-01",
    )

    # Assert
    call = mocked_get.call_args.kwargs
    assert (
        call["url"]
        == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.get_dataset_condition"
    )
    assert ("dataset", "GLBX.MDP3") in call["params"]
    assert ("start_date", "2018-01-01") in call["params"]
    assert ("end_date", "2020-01-01") in call["params"]
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_dataset_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "get", mocked_get := MagicMock())

    # Act
    historical_client.metadata.get_dataset_range(dataset="GLBX.MDP3")

    # Assert
    call = mocked_get.call_args.kwargs
    assert (
        call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.get_dataset_range"
    )
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["params"] == [
        ("dataset", "GLBX.MDP3"),
    ]
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_record_count_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    # Act
    historical_client.metadata.get_record_count(
        dataset="GLBX.MDP3",
        symbols=["ESH1"],
        schema="mbo",
        start="2020-12-28T12:00",
        end="2020-12-29",
        limit=1000000,
    )

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.get_record_count"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "symbols": "ESH1",
        "schema": "mbo",
        "start": "2020-12-28T12:00",
        "end": "2020-12-29",
        "stype_in": "raw_symbol",
        "limit": "1000000",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_billable_size_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    # Act
    historical_client.metadata.get_billable_size(
        dataset="GLBX.MDP3",
        symbols=["ESH1"],
        schema="mbo",
        start="2020-12-28T12:00",
        end="2020-12-29",
        limit=1000000,
    )

    # Assert
    call = mocked_post.call_args.kwargs
    assert (
        call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.get_billable_size"
    )
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "start": "2020-12-28T12:00",
        "end": "2020-12-29",
        "symbols": "ESH1",
        "schema": "mbo",
        "stype_in": "raw_symbol",
        "stype_out": "instrument_id",
        "limit": "1000000",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)


def test_get_cost_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None:
    # Arrange
    monkeypatch.setattr(requests, "post", mocked_post := MagicMock())

    # Act
    historical_client.metadata.get_cost(
        dataset="GLBX.MDP3",
        symbols=["ESH1"],
        schema="mbo",
        start="2020-12-28T12:00",
        end="2020-12-29",
        limit=1000000,
    )

    # Assert
    call = mocked_post.call_args.kwargs
    assert call["url"] == f"{historical_client.gateway}/v{db.API_VERSION}/metadata.get_cost"
    assert sorted(call["headers"].keys()) == ["accept", "user-agent"]
    assert call["headers"]["accept"] == "application/json"
    assert all(v in call["headers"]["user-agent"] for v in ("Databento/", "Python/"))
    assert call["data"] == {
        "dataset": "GLBX.MDP3",
        "start": "2020-12-28T12:00",
        "end": "2020-12-29",
        "symbols": "ESH1",
        "schema": "mbo",
        "stype_in": "raw_symbol",
        "stype_out": "instrument_id",
        "mode": "historical-streaming",
        "limit": "1000000",
    }
    assert call["timeout"] == (100, 100)
    assert isinstance(call["auth"], requests.auth.HTTPBasicAuth)

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (10):**
- `test_list_publishers_sends_expected_request`: Function definition
- `test_list_datasets_sends_expected_request`: Function definition
- `test_list_schemas_sends_expected_request`: Function definition
- `test_list_fields_sends_expected_request`: Function definition
- `test_list_unit_price_sends_expected_request`: Function definition
- `test_get_dataset_condition_sends_expected_request`: Function definition
- `test_get_dataset_range_sends_expected_request`: Function definition
- `test_get_record_count_sends_expected_request`: Function definition
- `test_get_billable_size_sends_expected_request`: Function definition
- `test_get_cost_sends_expected_request`: Function definition

**Dependencies:** 7 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from unittest.mock import MagicMock
import databento as db
import pytest
import requests
from databento.common.publishers import Dataset
from databento.historical.client import Historical
```

### Functions

#### 1. `test_list_publishers_sends_expected_request`

**Signature:**
```python
def test_list_publishers_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_list_publishers_sends_expected_request` (no docstring provided)

#### 2. `test_list_datasets_sends_expected_request`

**Signature:**
```python
def test_list_datasets_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_list_datasets_sends_expected_request` (no docstring provided)

#### 3. `test_list_schemas_sends_expected_request`

**Signature:**
```python
def test_list_schemas_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_list_schemas_sends_expected_request` (no docstring provided)

#### 4. `test_list_fields_sends_expected_request`

**Signature:**
```python
def test_list_fields_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_list_fields_sends_expected_request` (no docstring provided)

#### 5. `test_list_unit_price_sends_expected_request`

**Signature:**
```python
def test_list_unit_price_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
    dataset: Dataset | str,
) -> None
```

**Description:** Function `test_list_unit_price_sends_expected_request` (no docstring provided)

#### 6. `test_get_dataset_condition_sends_expected_request`

**Signature:**
```python
def test_get_dataset_condition_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_dataset_condition_sends_expected_request` (no docstring provided)

#### 7. `test_get_dataset_range_sends_expected_request`

**Signature:**
```python
def test_get_dataset_range_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_dataset_range_sends_expected_request` (no docstring provided)

#### 8. `test_get_record_count_sends_expected_request`

**Signature:**
```python
def test_get_record_count_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_record_count_sends_expected_request` (no docstring provided)

#### 9. `test_get_billable_size_sends_expected_request`

**Signature:**
```python
def test_get_billable_size_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_billable_size_sends_expected_request` (no docstring provided)

#### 10. `test_get_cost_sends_expected_request`

**Signature:**
```python
def test_get_cost_sends_expected_request(
    monkeypatch: pytest.MonkeyPatch,
    historical_client: Historical,
) -> None
```

**Description:** Function `test_get_cost_sends_expected_request` (no docstring provided)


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

- [databento/**/historical_metadata.py](../../databento/**/historical_metadata.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/historical/client.py](../../databento/historical/client.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **10 test functions**:

- `test_list_publishers_sends_expected_request`: 
- `test_list_datasets_sends_expected_request`: 
- `test_list_schemas_sends_expected_request`: 
- `test_list_fields_sends_expected_request`: 
- `test_list_unit_price_sends_expected_request`: 
- `test_get_dataset_condition_sends_expected_request`: 
- `test_get_dataset_range_sends_expected_request`: 
- `test_get_record_count_sends_expected_request`: 
- `test_get_billable_size_sends_expected_request`: 
- `test_get_cost_sends_expected_request`: 

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_metadata.py

# Run with verbose output
pytest tests/test_historical_metadata.py -v

# Run with coverage
pytest tests/test_historical_metadata.py --cov
```


---
