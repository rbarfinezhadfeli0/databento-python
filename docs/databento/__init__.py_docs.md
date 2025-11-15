# Documentation: databento/__init__.py
**File Path:** `databento/__init__.py`
**File Size:** 4712 bytes
**Lines of Code:** 162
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
- **Filename:** `__init__.py`
- **Extension:** `.py`
- **Directory:** `databento`
- **Relative Path:** `databento/__init__.py`
- **Total Lines:** 162
- **Code Lines:** 152
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** No
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
import logging
import warnings

from databento_dbn import DBN_VERSION
from databento_dbn import FIXED_PRICE_SCALE
from databento_dbn import UNDEF_ORDER_SIZE
from databento_dbn import UNDEF_PRICE
from databento_dbn import UNDEF_STAT_QUANTITY
from databento_dbn import UNDEF_TIMESTAMP
from databento_dbn import Action
from databento_dbn import BidAskPair
from databento_dbn import CMBP1Msg
from databento_dbn import Compression
from databento_dbn import ConsolidatedBidAskPair
from databento_dbn import Encoding
from databento_dbn import ErrorMsg
from databento_dbn import ImbalanceMsg
from databento_dbn import InstrumentClass
from databento_dbn import InstrumentDefMsg
from databento_dbn import MatchAlgorithm
from databento_dbn import MBOMsg
from databento_dbn import MBP1Msg
from databento_dbn import MBP10Msg
from databento_dbn import Metadata
from databento_dbn import OHLCVMsg
from databento_dbn import RType
from databento_dbn import Schema
from databento_dbn import SecurityUpdateAction
from databento_dbn import Side
from databento_dbn import StatMsg
from databento_dbn import StatType
from databento_dbn import StatUpdateAction
from databento_dbn import StatusAction
from databento_dbn import StatusMsg
from databento_dbn import StatusReason
from databento_dbn import SType
from databento_dbn import SymbolMappingMsg
from databento_dbn import SystemMsg
from databento_dbn import TradeMsg
from databento_dbn import TradingEvent
from databento_dbn import TriState
from databento_dbn import UserDefinedInstrument
from databento_dbn import VersionUpgradePolicy
from databento_dbn.v2 import BBO1MMsg
from databento_dbn.v2 import BBO1SMsg
from databento_dbn.v2 import CBBO1MMsg
from databento_dbn.v2 import CBBO1SMsg
from databento_dbn.v2 import TBBOMsg
from databento_dbn.v2 import TCBBOMsg

from databento.common import API_VERSION
from databento.common import bentologging
from databento.common import symbology
from databento.common.dbnstore import DBNStore
from databento.common.enums import Delivery
from databento.common.enums import FeedMode
from databento.common.enums import HistoricalGateway
from databento.common.enums import Packaging
from databento.common.enums import ReconnectPolicy
from databento.common.enums import RecordFlags
from databento.common.enums import RollRule
from databento.common.enums import SplitDuration
from databento.common.enums import SymbologyResolution
from databento.common.error import BentoClientError
from databento.common.error import BentoError
from databento.common.error import BentoHttpError
from databento.common.error import BentoServerError
from databento.common.publishers import Dataset
from databento.common.publishers import Publisher
from databento.common.publishers import Venue
from databento.common.symbology import InstrumentMap
from databento.common.types import DBNRecord
from databento.historical.client import Historical
from databento.live.client import Live
from databento.reference.client import Reference
from databento.version import __version__  # noqa


__all__ = [
    "API_VERSION",
    "DBN_VERSION",
    "FIXED_PRICE_SCALE",
    "UNDEF_ORDER_SIZE",
    "UNDEF_PRICE",
    "UNDEF_STAT_QUANTITY",
    "UNDEF_TIMESTAMP",
    "Action",
    "BBO1MMsg",
    "BBO1SMsg",
    "BentoClientError",
    "BentoError",
    "BentoHttpError",
    "BentoServerError",
    "BidAskPair",
    "CBBO1MMsg",
    "CBBO1SMsg",
    "CMBP1Msg",
    "Compression",
    "ConsolidatedBidAskPair",
    "DBNRecord",
    "DBNStore",
    "Dataset",
    "Delivery",
    "Encoding",
    "ErrorMsg",
    "FeedMode",
    "Historical",
    "HistoricalGateway",
    "ImbalanceMsg",
    "InstrumentClass",
    "InstrumentDefMsg",
    "InstrumentMap",
    "Live",
    "MBOMsg",
    "MBP1Msg",
    "MBP10Msg",
    "MatchAlgorithm",
    "Metadata",
    "OHLCVMsg",
    "Packaging",
    "Publisher",
    "RType",
    "ReconnectPolicy",
    "RecordFlags",
    "Reference",
    "RollRule",
    "SType",
    "Schema",
    "SecurityUpdateAction",
    "Side",
    "SplitDuration",
    "StatMsg",
    "StatType",
    "StatUpdateAction",
    "StatusAction",
    "StatusMsg",
    "StatusReason",
    "SymbolMappingMsg",
    "SymbologyResolution",
    "SystemMsg",
    "TBBOMsg",
    "TBBOMsg",
    "TCBBOMsg",
    "TradeMsg",
    "TradingEvent",
    "TriState",
    "UserDefinedInstrument",
    "Venue",
    "VersionUpgradePolicy",
]

# Setup logging
logging.getLogger(__name__).addHandler(logging.NullHandler())

# Setup deprecation warnings
warnings.simplefilter("always", DeprecationWarning)

# Convenience imports
enable_logging = bentologging.enable_logging
read_dbn = DBNStore.from_file
map_symbols_csv = symbology.map_symbols_csv
map_symbols_json = symbology.map_symbols_json

```

---
## High-Level Overview
### Purpose

This is a **package initialization file** for the `databento` module. It defines the public API and initializes the package namespace.

### Key Components

**Dependencies:** 74 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import logging
import warnings
from databento_dbn import DBN_VERSION
from databento_dbn import FIXED_PRICE_SCALE
from databento_dbn import UNDEF_ORDER_SIZE
from databento_dbn import UNDEF_PRICE
from databento_dbn import UNDEF_STAT_QUANTITY
from databento_dbn import UNDEF_TIMESTAMP
from databento_dbn import Action
from databento_dbn import BidAskPair
from databento_dbn import CMBP1Msg
from databento_dbn import Compression
from databento_dbn import ConsolidatedBidAskPair
from databento_dbn import Encoding
from databento_dbn import ErrorMsg
from databento_dbn import ImbalanceMsg
from databento_dbn import InstrumentClass
from databento_dbn import InstrumentDefMsg
from databento_dbn import MatchAlgorithm
from databento_dbn import MBOMsg
from databento_dbn import MBP1Msg
from databento_dbn import MBP10Msg
from databento_dbn import Metadata
from databento_dbn import OHLCVMsg
from databento_dbn import RType
from databento_dbn import Schema
from databento_dbn import SecurityUpdateAction
from databento_dbn import Side
from databento_dbn import StatMsg
from databento_dbn import StatType
... and 44 more imports
```


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [databento/common.py](../../databento/common.py)
- [databento/common/dbnstore.py](../../databento/common/dbnstore.py)
- [databento/common/enums.py](../../databento/common/enums.py)
- [databento/common/error.py](../../databento/common/error.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/common/symbology.py](../../databento/common/symbology.py)
- [databento/common/types.py](../../databento/common/types.py)
- [databento/historical/client.py](../../databento/historical/client.py)
- [databento/live/client.py](../../databento/live/client.py)
- [databento/reference/client.py](../../databento/reference/client.py)
- [databento/version.py](../../databento/version.py)
- [tests/**/test___init__.py](../../tests/**/test___init__.py)

### Folder Context

This file is part of the `databento` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test___init__.py`
- `tests/**/test_*__init__*.py`

Run all tests:
```bash
pytest
```


---
