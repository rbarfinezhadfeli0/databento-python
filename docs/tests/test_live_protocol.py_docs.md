# Documentation: tests/test_live_protocol.py
**File Path:** `tests/test_live_protocol.py`
**File Size:** 2751 bytes
**Lines of Code:** 105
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
- **Filename:** `test_live_protocol.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_live_protocol.py`
- **Total Lines:** 105
- **Code Lines:** 88
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** Yes
- **Is Test File:** Yes

---
## Original Source Code
```py
import asyncio
from unittest.mock import MagicMock

import pytest
from databento.common.publishers import Dataset
from databento.live.protocol import DatabentoLiveProtocol
from databento_dbn import Schema
from databento_dbn import SType

from tests.mockliveserver.fixture import MockLiveServerInterface


@pytest.mark.parametrize(
    "dataset",
    [
        Dataset.GLBX_MDP3,
        Dataset.XNAS_ITCH,
        Dataset.OPRA_PILLAR,
        Dataset.DBEQ_BASIC,
        Dataset.IFEU_IMPACT,
        Dataset.NDEX_IMPACT,
    ],
)
async def test_protocol_connection(
    mock_live_server: MockLiveServerInterface,
    test_live_api_key: str,
    dataset: Dataset,
) -> None:
    """
    Test the low-level DatabentoLiveProtocol can be used to establish a
    connection to the live subscription gateway.
    """
    # Arrange
    transport, protocol = await asyncio.get_event_loop().create_connection(
        protocol_factory=lambda: DatabentoLiveProtocol(
            api_key=test_live_api_key,
            dataset=dataset,
        ),
        host=mock_live_server.host,
        port=mock_live_server.port,
    )

    # Act, Assert
    await asyncio.wait_for(protocol.authenticated, timeout=1)
    transport.close()
    await asyncio.wait_for(protocol.disconnected, timeout=1)


@pytest.mark.parametrize(
    "dataset",
    [
        Dataset.GLBX_MDP3,
        Dataset.XNAS_ITCH,
        Dataset.OPRA_PILLAR,
        Dataset.DBEQ_BASIC,
        Dataset.IFEU_IMPACT,
        Dataset.NDEX_IMPACT,
    ],
)
async def test_protocol_connection_streaming(
    monkeypatch: pytest.MonkeyPatch,
    mock_live_server: MockLiveServerInterface,
    test_live_api_key: str,
    dataset: Dataset,
) -> None:
    """
    Test the low-level DatabentoLiveProtocol can be used to stream DBN records
    from the live subscription gateway.
    """
    # Arrange
    monkeypatch.setattr(
        DatabentoLiveProtocol,
        "received_metadata",
        metadata_mock := MagicMock(),
    )
    monkeypatch.setattr(
        DatabentoLiveProtocol,
        "received_record",
        record_mock := MagicMock(),
    )

    _, protocol = await asyncio.get_event_loop().create_connection(
        protocol_factory=lambda: DatabentoLiveProtocol(
            api_key=test_live_api_key,
            dataset=dataset,
        ),
        host=mock_live_server.host,
        port=mock_live_server.port,
    )

    await asyncio.wait_for(protocol.authenticated, timeout=1)

    # Act
    protocol.subscribe(
        schema=Schema.TRADES,
        symbols="TEST",
        stype_in=SType.RAW_SYMBOL,
    )

    protocol.start()
    await asyncio.wait_for(protocol.disconnected, timeout=1)

    # Assert
    assert metadata_mock.call_count == 1
    assert record_mock.call_count == 4

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (2):**
- `(async) test_protocol_connection`: Test the low-level DatabentoLiveProtocol can be used to establish a
    connection to the live subsc
- `(async) test_protocol_connection_streaming`: Test the low-level DatabentoLiveProtocol can be used to stream DBN records
    from the live subscri

**Dependencies:** 8 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import asyncio
from unittest.mock import MagicMock
import pytest
from databento.common.publishers import Dataset
from databento.live.protocol import DatabentoLiveProtocol
from databento_dbn import Schema
from databento_dbn import SType
from tests.mockliveserver.fixture import MockLiveServerInterface
```

### Functions

#### 1. `test_protocol_connection` (async)

**Signature:**
```python
async def test_protocol_connection(
    mock_live_server: MockLiveServerInterface,
    test_live_api_key: str,
    dataset: Dataset,
) -> None
```

**Description:**
Test the low-level DatabentoLiveProtocol can be used to establish a
    connection to the live subscription gateway.

#### 2. `test_protocol_connection_streaming` (async)

**Signature:**
```python
async def test_protocol_connection_streaming(
    monkeypatch: pytest.MonkeyPatch,
    mock_live_server: MockLiveServerInterface,
    test_live_api_key: str,
    dataset: Dataset,
) -> None
```

**Description:**
Test the low-level DatabentoLiveProtocol can be used to stream DBN records
    from the live subscription gateway.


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


---
## Related Files
### Directly Related Files

- [databento/**/live_protocol.py](../../databento/**/live_protocol.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/live/protocol.py](../../databento/live/protocol.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **2 test functions**:

- `test_protocol_connection`: Test the low-level DatabentoLiveProtocol can be used to establish a
    connecti
- `test_protocol_connection_streaming`: Test the low-level DatabentoLiveProtocol can be used to stream DBN records
    f

### Running Tests

```bash
# Run this specific test file
pytest tests/test_live_protocol.py

# Run with verbose output
pytest tests/test_live_protocol.py -v

# Run with coverage
pytest tests/test_live_protocol.py --cov
```


---
