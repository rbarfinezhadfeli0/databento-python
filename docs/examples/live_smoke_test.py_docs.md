# Documentation: examples/live_smoke_test.py
**File Path:** `examples/live_smoke_test.py`
**File Size:** 3895 bytes
**Lines of Code:** 135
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
- **Filename:** `live_smoke_test.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/live_smoke_test.py`
- **Total Lines:** 135
- **Code Lines:** 103
- **Number of Classes:** 0
- **Number of Functions:** 6
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
#!/usr/bin/python3

import argparse
import os
import typing

from databento import Dataset
from databento import Live
from databento import RecordFlags
from databento import Schema
from databento import SType
from databento_dbn import ErrorMsg
from databento_dbn import MBOMsg
from databento_dbn import RType
from databento_dbn import SymbolMappingMsg


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="Python client")
    parser.add_argument("--gateway", type=str, help="Gateway to connect")
    parser.add_argument("--port", type=int, default=13000, help="Gatewat port to connect")
    parser.add_argument(
        "--api-key-env-var",
        type=str,
        help="Gateway to connect as Gateway::port",
        default="DATABENTO_API_KEY",
    )
    parser.add_argument("--dataset", type=Dataset, help="Dataset")
    parser.add_argument("--schema", type=Schema, help="Schema")
    parser.add_argument("--stype", type=SType, help="SType")
    parser.add_argument("--symbols", type=str, help="Symbols")
    parser.add_argument("--start", type=str, default=None, help="Start time (rfc-339)")
    parser.add_argument(
        "--use-snapshot",
        action="store_true",
        help="Whether or not to request snapshot subscription",
    )

    return parser.parse_args()


def run_client(args: argparse.Namespace) -> None:
    client = Live(key=get_api_key(args.api_key_env_var), gateway=args.gateway, port=args.port)

    client.subscribe(
        dataset=args.dataset,
        schema=args.schema,
        stype_in=args.stype,
        symbols=args.symbols,
        start=args.start,
    )

    print("Starting client...")

    for record in client:
        if is_expected_record(args, record):
            print(f"Received expected record {record}")
            break
        elif isinstance(record, ErrorMsg):
            raise ValueError(f"Received error {record.err}")
        else:
            print(f"{record}")

    print("Finished client")


def run_client_with_snapshot(args: argparse.Namespace) -> None:
    client = Live(key=get_api_key(args.api_key_env_var), gateway=args.gateway, port=args.port)

    client.subscribe(
        dataset=args.dataset,
        schema=args.schema,
        stype_in=args.stype,
        symbols=args.symbols,
        snapshot=True,
    )

    received_snapshot_record = False

    print("Starting client...")

    for record in client:
        if isinstance(record, SymbolMappingMsg):
            continue
        elif isinstance(record, MBOMsg):
            if record.flags & RecordFlags.F_SNAPSHOT:
                received_snapshot_record = True
            else:
                print(f"Received expected record {record}")
                break
        elif isinstance(record, ErrorMsg):
            raise ValueError(f"Received error {record.err}")
        else:
            raise ValueError(f"Received unexpected record {record}")

    print("Finished client")

    assert received_snapshot_record


def is_expected_record(args: argparse.Namespace, record: typing.Any) -> bool:
    try:
        start = int(args.start)
    except Exception:
        start = None

    # For start != 0 we stop at SymbolMappingMsg so that the tests can be run outside trading hours
    should_expect_symbol_mapping = args.stype != SType.INSTRUMENT_ID and (
        start is None or start != 0
    )
    if should_expect_symbol_mapping:
        return isinstance(record, SymbolMappingMsg)
    else:
        return record.rtype == RType.from_schema(args.schema)


def get_api_key(api_key_name: str) -> str:
    api_key = os.getenv(api_key_name)
    if not api_key:
        raise ValueError(f"Invalid api_key {api_key_name}")

    return api_key


def main() -> None:
    args = parse_args()

    if args.use_snapshot:
        run_client_with_snapshot(args)
    else:
        run_client(args)


if __name__ == "__main__":
    main()

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (6):**
- `parse_args`: Function definition
- `run_client`: Function definition
- `run_client_with_snapshot`: Function definition
- `is_expected_record`: Function definition
- `get_api_key`: Function definition
- `main`: Function definition

**Dependencies:** 12 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import argparse
import os
import typing
from databento import Dataset
from databento import Live
from databento import RecordFlags
from databento import Schema
from databento import SType
from databento_dbn import ErrorMsg
from databento_dbn import MBOMsg
from databento_dbn import RType
from databento_dbn import SymbolMappingMsg
```

### Functions

#### 1. `parse_args`

**Signature:**
```python
def parse_args() -> argparse.Namespace
```

**Description:** Function `parse_args` (no docstring provided)

#### 2. `run_client`

**Signature:**
```python
def run_client(args: argparse.Namespace) -> None
```

**Description:** Function `run_client` (no docstring provided)

#### 3. `run_client_with_snapshot`

**Signature:**
```python
def run_client_with_snapshot(args: argparse.Namespace) -> None
```

**Description:** Function `run_client_with_snapshot` (no docstring provided)

#### 4. `is_expected_record`

**Signature:**
```python
def is_expected_record(args: argparse.Namespace, record: typing.Any) -> bool
```

**Description:** Function `is_expected_record` (no docstring provided)

#### 5. `get_api_key`

**Signature:**
```python
def get_api_key(api_key_name: str) -> str
```

**Description:** Function `get_api_key` (no docstring provided)

#### 6. `main`

**Signature:**
```python
def main() -> None
```

**Description:** Function `main` (no docstring provided)


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices

- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [tests/**/test_live_smoke_test.py](../../tests/**/test_live_smoke_test.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_live_smoke_test.py`
- `tests/**/test_*live_smoke_test*.py`

Run all tests:
```bash
pytest
```


---
