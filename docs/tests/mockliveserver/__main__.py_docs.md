# Documentation: tests/mockliveserver/__main__.py
**File Path:** `tests/mockliveserver/__main__.py`
**File Size:** 2949 bytes
**Lines of Code:** 114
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
- **Filename:** `__main__.py`
- **Extension:** `.py`
- **Directory:** `tests/mockliveserver`
- **Relative Path:** `tests/mockliveserver/__main__.py`
- **Total Lines:** 114
- **Code Lines:** 90
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** Yes
- **Is Test File:** No

---
## Original Source Code
```py
import argparse
import asyncio
import logging
import os
import sys
from collections import defaultdict
from socket import AF_INET

from databento.common.publishers import Dataset
from databento_dbn import Schema

from tests.mockliveserver.controller import Controller
from tests.mockliveserver.source import ReplayProtocol

from .server import MockLiveServerProtocol
from .server import SessionMode


logger = logging.getLogger(__name__)


parser = argparse.ArgumentParser()
parser.add_argument(
    "host",
    help="the hostname to bind; defaults to `localhost`",
    nargs="?",
    default="localhost",
)
parser.add_argument(
    "-p",
    "--port",
    help="the port to bind; defaults to an open port",
    type=int,
    default=0,
)
parser.add_argument(
    "-e",
    "--echo",
    help="a file to write echos of gateway control messages to",
    default=os.devnull,
)
parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
    help="enabled debug logging",
)


async def main() -> None:
    params = parser.parse_args(sys.argv[1:])

    # Setup console logging handler
    log_level = logging.DEBUG if params.verbose else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s %(levelname)s %(message)s",
        stream=sys.stderr,
    )

    logger.info("mockliveserver starting")
    loop = asyncio.get_running_loop()

    api_key_table: dict[str, set[str]] = defaultdict(set)
    file_replay_table: dict[tuple[Dataset, Schema], ReplayProtocol] = {}
    sessions: list[MockLiveServerProtocol] = []
    echo_stream = open(params.echo, "wb", buffering=0)

    def protocol_factory() -> MockLiveServerProtocol:
        protocol = MockLiveServerProtocol(
            loop=loop,
            mode=SessionMode.FILE_REPLAY,
            api_key_table=api_key_table,
            file_replay_table=file_replay_table,
            echo_stream=echo_stream,
        )
        sessions.append(protocol)
        return protocol

    # Create server for incoming connections
    server = await loop.create_server(
        protocol_factory=protocol_factory,
        family=AF_INET,  # force ipv4
        host=params.host,
        port=params.port,
        start_serving=True,
    )
    ip, port, *_ = server._sockets[-1].getsockname()  # type: ignore [attr-defined]

    # Create command interface for stdin
    _ = Controller(
        server=server,
        api_key_table=api_key_table,
        file_replay_table=file_replay_table,
        sessions=sessions,
        loop=loop,
    )

    # Log Arguments
    logger.info("host: %s (%s)", params.host, ip)
    logger.info("port: %d", port)
    logger.info("echo: %s", params.echo)
    logger.info("verbose: %s", params.verbose)
    logger.info("mockliveserver now serving")

    try:
        await server.serve_forever()
    except asyncio.CancelledError:
        logger.info("terminating mock live server")

    echo_stream.close()


asyncio.run(main())

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (2):**
- `protocol_factory`: Function definition
- `(async) main`: Function definition

**Dependencies:** 13 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import argparse
import asyncio
import logging
import os
import sys
from collections import defaultdict
from socket import AF_INET
from databento.common.publishers import Dataset
from databento_dbn import Schema
from tests.mockliveserver.controller import Controller
from tests.mockliveserver.source import ReplayProtocol
from .server import MockLiveServerProtocol
from .server import SessionMode
```

### Functions

#### 1. `protocol_factory`

**Signature:**
```python
def protocol_factory() -> MockLiveServerProtocol
```

**Description:** Function `protocol_factory` (no docstring provided)

#### 2. `main` (async)

**Signature:**
```python
async def main() -> None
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
- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [databento/common/publishers.py](../../databento/common/publishers.py)
- [tests/mockliveserver/server.py](../../tests/mockliveserver/server.py)

### Folder Context

This file is part of the `tests/mockliveserver` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test___main__.py`
- `tests/**/test_*__main__*.py`

Run all tests:
```bash
pytest
```


---
