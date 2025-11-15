# Documentation: databento/reference/client.py
**File Path:** `databento/reference/client.py`
**File Size:** 2300 bytes
**Lines of Code:** 84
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
- **Filename:** `client.py`
- **Extension:** `.py`
- **Directory:** `databento/reference`
- **Relative Path:** `databento/reference/client.py`
- **Total Lines:** 84
- **Code Lines:** 63
- **Number of Classes:** 1
- **Number of Functions:** 3
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

import logging
import os

from databento.common.enums import HistoricalGateway
from databento.common.validation import validate_gateway
from databento.reference.api.adjustment import AdjustmentFactorsHttpAPI
from databento.reference.api.corporate import CorporateActionsHttpAPI
from databento.reference.api.security import SecurityMasterHttpAPI


logger = logging.getLogger(__name__)


class Reference:
    """
    Provides a client connection class for requesting reference data from the
    Databento API servers.

    Parameters
    ----------
    key : str, optional
        The user API key for authentication.
        If `None` then the `DATABENTO_API_KEY` environment variable is used.
    gateway : HistoricalGateway or str, default HistoricalGateway.BO1
        The API server gateway.
        If `None` then the default gateway is used.

    Examples
    --------
    > import databento as db
    > client = db.Reference('YOUR_API_KEY')

    """

    def __init__(
        self,
        key: str | None = None,
        gateway: HistoricalGateway | str = HistoricalGateway.BO1,
    ):
        if key is None:
            key = os.environ.get("DATABENTO_API_KEY")
        if key is None or not isinstance(key, str) or key.isspace():
            raise ValueError(f"invalid API key, was {key}")

        try:
            gateway = HistoricalGateway(gateway)
        except ValueError:
            gateway = validate_gateway(str(gateway))

        self._key = key
        self._gateway = gateway

        self.adjustment_factors = AdjustmentFactorsHttpAPI(key=key, gateway=gateway)
        self.corporate_actions = CorporateActionsHttpAPI(key=key, gateway=gateway)
        self.security_master = SecurityMasterHttpAPI(key=key, gateway=gateway)

        # Not logging security sensitive `key`
        logger.info("Initialized %s(gateway=%s)", type(self).__name__, self.gateway)

    @property
    def key(self) -> str:
        """
        Return the user API key for the client.

        Returns
        -------
        str

        """
        return self._key

    @property
    def gateway(self) -> str:
        """
        Return the API server gateway for the client.

        Returns
        -------
        str

        """
        return self._gateway

```

---
## High-Level Overview
### Purpose

This file implements a **client** class for interacting with databento services. It provides the main interface for making API requests and handling responses.

### Key Components

**Classes (1):**
- `Reference`: Provides a client connection class for requesting reference data from the
    Databento API servers.

**Functions (3):**
- `__init__`: Function definition
- `key`: Return the user API key for the client.

        Returns
        -------
        str
- `gateway`: Return the API server gateway for the client.

        Returns
        -------
        str

**Dependencies:** 8 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
import logging
import os
from databento.common.enums import HistoricalGateway
from databento.common.validation import validate_gateway
from databento.reference.api.adjustment import AdjustmentFactorsHttpAPI
from databento.reference.api.corporate import CorporateActionsHttpAPI
from databento.reference.api.security import SecurityMasterHttpAPI
```

### Classes

#### 1. `Reference`

**Description:**
Provides a client connection class for requesting reference data from the
    Databento API servers.

    Parameters
    ----------
    key : str, optional
        The user API key for authentication.
        If `None` then the `DATABENTO_API_KEY` environment variable is used.
    gateway : HistoricalGateway or str, default HistoricalGateway.BO1
        The API server gateway.
        If `None` then the default gateway is used.

    Examples
    --------
    > import databento as db
    > client = db.Reference('YOUR_API_KEY')

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(
        self,
        key: str | None = None,
        gateway: HistoricalGateway | str = HistoricalGateway.BO1,
    )
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `key`

**Signature:**
```python
def key(self) -> str
```

**Description:**
Return the user API key for the client.

        Returns
        -------
        str

#### 3. `gateway`

**Signature:**
```python
def gateway(self) -> str
```

**Description:**
Return the API server gateway for the client.

        Returns
        -------
        str


---
## Usage Examples
### Basic Import Example

```python
from databento.reference.client import Reference

# Create an instance
client = Reference()
```


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity
- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [databento/common/enums.py](../../databento/common/enums.py)
- [databento/common/validation.py](../../databento/common/validation.py)
- [databento/reference/api/adjustment.py](../../databento/reference/api/adjustment.py)
- [databento/reference/api/corporate.py](../../databento/reference/api/corporate.py)
- [databento/reference/api/security.py](../../databento/reference/api/security.py)
- [tests/**/test_client.py](../../tests/**/test_client.py)

### Folder Context

This file is part of the `databento/reference` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_client.py`
- `tests/**/test_*client*.py`

Run all tests:
```bash
pytest
```


---
