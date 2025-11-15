# Documentation: tests/mockliveserver/controller.py
**File Path:** `tests/mockliveserver/controller.py`
**File Size:** 5520 bytes
**Lines of Code:** 153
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
- **Filename:** `controller.py`
- **Extension:** `.py`
- **Directory:** `tests/mockliveserver`
- **Relative Path:** `tests/mockliveserver/controller.py`
- **Total Lines:** 153
- **Code Lines:** 124
- **Number of Classes:** 1
- **Number of Functions:** 9
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** Yes
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

import argparse
import asyncio
import logging
import sys
from collections.abc import Mapping
from collections.abc import MutableMapping
from pathlib import Path

from databento.common.cram import BUCKET_ID_LENGTH
from databento.common.publishers import Dataset
from databento_dbn import Schema

from tests.mockliveserver.server import MockLiveServerProtocol
from tests.mockliveserver.source import FileReplay
from tests.mockliveserver.source import ReplayProtocol


logger = logging.getLogger(__name__)


class Controller:
    command_parser = argparse.ArgumentParser(prog="mockliveserver")
    subparsers = command_parser.add_subparsers(dest="command")

    close_command = subparsers.add_parser("close", help="close the mock live server")

    active_count = subparsers.add_parser(
        "active_count",
        help="log the number of active connections",
    )

    add_key = subparsers.add_parser("add_key", help="add an API key to the mock live server")
    add_key.add_argument("key", type=str)

    del_key = subparsers.add_parser("del_key", help="delete an API key from the mock live server")
    del_key.add_argument("key", type=str)

    add_dbn = subparsers.add_parser("add_dbn", help="add a dbn file for replay")
    add_dbn.add_argument("dataset", type=str)
    add_dbn.add_argument("schema", type=str)
    add_dbn.add_argument("dbn_file", type=str)

    disconnect = subparsers.add_parser("disconnect", help="disconnect a live session")
    disconnect.add_argument("session_id", type=str)

    def __init__(
        self,
        server: asyncio.base_events.Server,
        api_key_table: Mapping[str, set[str]],
        file_replay_table: MutableMapping[tuple[Dataset, Schema], ReplayProtocol],
        sessions: list[MockLiveServerProtocol],
        loop: asyncio.AbstractEventLoop,
    ) -> None:
        self._server = server
        self._api_key_table = api_key_table
        self._file_replay_table = file_replay_table
        self._sessions = sessions
        self._loop = loop

        self._read_task = loop.create_task(self._read_commands())

    async def _read_commands(self) -> None:
        while self._server.is_serving():
            line = await self._loop.run_in_executor(None, sys.stdin.readline)
            self.data_received(line.strip())

    def data_received(self, command_str: str) -> None:
        params = self.command_parser.parse_args(command_str.split())
        command_func = getattr(self, f"_command_{params.command}", None)
        if command_func is None:
            raise ValueError(f"{params.command} does not have a command handler")
        else:
            logger.info("received command: %s", command_str)
            command_params = dict(params._get_kwargs())
            command_params.pop("command")
            try:
                command_func(**command_params)
            except Exception:
                logger.exception("error processing command: %s", params.command)
                print(f"nack: {command_str}", flush=True)
            else:
                print(f"ack: {command_str}", flush=True)

    def _command_close(self, *_: str) -> None:
        """
        Close the server.
        """
        self._read_task.cancel()
        self._loop.call_soon(self._server.close)

    def _command_active_count(self, *_: str) -> None:
        """
        Log the number of active connections.
        """
        # _active_count was removed in Python 3.13
        if hasattr(self._server, "_active_count"):
            count = self._server._active_count
        else:
            count = len(self._server._clients)  # type: ignore [attr-defined]

        logger.info("active connections: %d", count)

    def _command_add_key(self, key: str) -> None:
        """
        Add an API key to the server.
        """
        if len(key) < BUCKET_ID_LENGTH:
            logger.error("api key must be at least %d characters long", BUCKET_ID_LENGTH)
            return

        bucket_id = key[-BUCKET_ID_LENGTH:]
        self._api_key_table[bucket_id].add(key)
        logger.info("added api key '%s'", key)

    def _command_del_key(self, key: str) -> None:
        """
        Remove API key from the server.
        """
        if len(key) < BUCKET_ID_LENGTH:
            logger.error("api key must be at least %d characters long", BUCKET_ID_LENGTH)
            return

        bucket_id = key[-BUCKET_ID_LENGTH:]
        self._api_key_table[bucket_id].remove(key)
        logger.info("deleted api key '%s'", key)

    def _command_add_dbn(self, dataset: str, schema: str, dbn_file: str) -> None:
        """
        Add a DBN file for streaming.
        """
        try:
            dataset_valid = Dataset(dataset)
            schema_valid = Schema(schema)
        except ValueError as exc:
            logger.error("invalid parameter value: %s", exc)
            return

        dbn_path = Path(dbn_file)
        if not dbn_path.exists() or not dbn_path.is_file():
            logger.error("invalid file path: %s", dbn_path)
            return

        self._file_replay_table[(dataset_valid, schema_valid)] = FileReplay(dbn_path)

    def _command_disconnect(self, session_id: str | None) -> None:
        for session in self._sessions:
            if session_id is None or session.session_id == session_id:
                logger.info("disconnecting session %s", session.session_id)
                session.transport.abort()
                return
        raise ValueError(f"no session with id {session_id}")

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (1):**
- `Controller`: Class definition

**Functions (9):**
- `__init__`: Function definition
- `data_received`: Function definition
- `_command_close`: Close the server.
- `_command_active_count`: Log the number of active connections.
- `_command_add_key`: Add an API key to the server.
- `_command_del_key`: Remove API key from the server.
- `_command_add_dbn`: Add a DBN file for streaming.
- `_command_disconnect`: Function definition
- `(async) _read_commands`: Function definition

**Dependencies:** 14 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
import argparse
import asyncio
import logging
import sys
from collections.abc import Mapping
from collections.abc import MutableMapping
from pathlib import Path
from databento.common.cram import BUCKET_ID_LENGTH
from databento.common.publishers import Dataset
from databento_dbn import Schema
from tests.mockliveserver.server import MockLiveServerProtocol
from tests.mockliveserver.source import FileReplay
from tests.mockliveserver.source import ReplayProtocol
```

### Classes

#### 1. `Controller`

**Description:** Class `Controller` (no docstring provided)

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(
        self,
        server: asyncio.base_events.Server,
        api_key_table: Mapping[str, set[str]],
        file_replay_table: MutableMapping[tuple[Dataset, Schema], ReplayProtocol],
        sessions: list[MockLiveServerProtocol],
        loop: asyncio.AbstractEventLoop,
    ) -> None
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `data_received`

**Signature:**
```python
def data_received(self, command_str: str) -> None
```

**Description:** Function `data_received` (no docstring provided)

#### 3. `_command_close`

**Signature:**
```python
def _command_close(self, *_: str) -> None
```

**Description:**
Close the server.

#### 4. `_command_active_count`

**Signature:**
```python
def _command_active_count(self, *_: str) -> None
```

**Description:**
Log the number of active connections.

#### 5. `_command_add_key`

**Signature:**
```python
def _command_add_key(self, key: str) -> None
```

**Description:**
Add an API key to the server.

#### 6. `_command_del_key`

**Signature:**
```python
def _command_del_key(self, key: str) -> None
```

**Description:**
Remove API key from the server.

#### 7. `_command_add_dbn`

**Signature:**
```python
def _command_add_dbn(self, dataset: str, schema: str, dbn_file: str) -> None
```

**Description:**
Add a DBN file for streaming.

#### 8. `_command_disconnect`

**Signature:**
```python
def _command_disconnect(self, session_id: str | None) -> None
```

**Description:** Function `_command_disconnect` (no docstring provided)

#### 9. `_read_commands` (async)

**Signature:**
```python
async def _read_commands(self) -> None
```

**Description:** Function `_read_commands` (no docstring provided)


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
- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [databento/common/cram.py](../../databento/common/cram.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)

### Folder Context

This file is part of the `tests/mockliveserver` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_controller.py`
- `tests/**/test_*controller*.py`

Run all tests:
```bash
pytest
```


---
