# Documentation: databento/live/gateway.py
**File Path:** `databento/live/gateway.py`
**File Size:** 5454 bytes
**Lines of Code:** 231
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
- **Filename:** `gateway.py`
- **Extension:** `.py`
- **Directory:** `databento/live`
- **Relative Path:** `databento/live/gateway.py`
- **Total Lines:** 231
- **Code Lines:** 174
- **Number of Classes:** 8
- **Number of Functions:** 8
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

import dataclasses
import logging
from io import BytesIO
from operator import attrgetter
from typing import SupportsBytes
from typing import TypeVar

from databento_dbn import Encoding
from databento_dbn import Schema
from databento_dbn import SType

from databento.common.publishers import Dataset
from databento.common.system import USER_AGENT


logger = logging.getLogger(__name__)

T = TypeVar("T", bound="GatewayControl")


@dataclasses.dataclass
class GatewayControl(SupportsBytes):
    """
    Base class for gateway control messages.
    """

    @classmethod
    def parse(cls: type[T], line: str | bytes) -> T:
        """
        Parse a message of type `T` from a string.

        Parameters
        ----------
        line : str | bytes
            The data to parse into a GatewayControl message.

        Returns
        -------
        T

        Raises
        ------
        ValueError
            If the line fails to parse.

        """
        if isinstance(line, bytes):
            line = line.decode("utf-8")

        if not line.endswith("\n"):
            raise ValueError(f"'{line!r}' does not end with a newline")

        split_tokens = [t.partition("=") for t in line.strip().split("|")]
        data_dict = {k: v for k, _, v in split_tokens}

        try:
            return cls(**data_dict)
        except TypeError:
            raise ValueError(
                f"'{line!r}'is not a parsible {cls.__name__}",
            ) from None

    def __str__(self) -> str:
        fields = tuple(map(attrgetter("name"), dataclasses.fields(self)))
        values = tuple(getattr(self, f) for f in fields)
        tokens = "|".join(f"{k}={v}" for k, v in zip(fields, values) if v is not None)
        return f"{tokens}\n"

    def __bytes__(self) -> bytes:
        return str(self).encode("utf-8")


@dataclasses.dataclass
class Greeting(GatewayControl):
    """
    A greeting message is sent by the gateway upon connection.
    """

    lsg_version: str


@dataclasses.dataclass
class ChallengeRequest(GatewayControl):
    """
    A challenge request is sent by the gateway upon connection.
    """

    cram: str


@dataclasses.dataclass
class AuthenticationResponse(GatewayControl):
    """
    An authentication response is sent by the gateway after a valid
    authentication request is sent to the gateway.
    """

    success: str
    error: str | None = None
    session_id: str | None = None


@dataclasses.dataclass
class AuthenticationRequest(GatewayControl):
    """
    An authentication request is sent to the gateway after a challenge response
    is received.

    This is required to authenticate a user.

    """

    auth: str
    dataset: Dataset | str
    encoding: Encoding = Encoding.DBN
    details: str | None = None
    ts_out: str = "0"
    heartbeat_interval_s: int | None = None
    client: str = USER_AGENT


@dataclasses.dataclass
class SubscriptionRequest(GatewayControl):
    """
    A subscription request is sent to the gateway upon request from the client.
    """

    schema: Schema | str
    stype_in: SType
    symbols: str
    start: int | None = None
    snapshot: int = 0


@dataclasses.dataclass
class SessionStart(GatewayControl):
    """
    A session start message is sent to the gateway upon request from the
    client.
    """

    start_session: str = "0"


def parse_gateway_message(line: str) -> GatewayControl:
    """
    Parse a gateway message from a string.

    Returns
    -------
    GatewayControl

    Raises
    ------
    ValueError
        If `line` is not a parsible GatewayControl message.

    """
    for message_cls in GatewayControl.__subclasses__():
        try:
            return message_cls.parse(line)
        except ValueError:
            continue
    raise ValueError(f"'{line.strip()}' is not a parsible gateway message")


class GatewayDecoder:
    """
    Decoder for gateway control messages.
    """

    def __init__(self) -> None:
        self.__buffer = BytesIO()

    @property
    def buffer(self) -> BytesIO:
        """
        The internal buffer for decoding messages.

        Returns
        -------
        BytesIO

        """
        return self.__buffer

    def write(self, data: bytes) -> None:
        """
        Write data to the decoder's buffer. This will make the data available
        for decoding.

        Parameters
        ----------
        data : bytes
            The data to write.

        """
        self.__buffer.seek(0, 2)  # seek to end
        self.__buffer.write(data)

    def decode(self) -> list[GatewayControl]:
        """
        Decode messages from the decoder's buffer. This will consume decoded
        data from the buffer.

        Returns
        -------
        list[GatewayControl]

        """
        self.__buffer.seek(0)  # rewind
        buffer_lines = self.__buffer.getvalue().splitlines(keepends=True)

        cursor = 0
        messages = []
        for line in buffer_lines:
            if not line.endswith(b"\n"):
                break
            try:
                message = parse_gateway_message(line.decode("utf-8"))
            except ValueError:
                logger.exception("could not parse gateway message: %s", line)
                raise
            else:
                cursor += len(line)
                messages.append(message)

        self.__buffer = BytesIO(self.__buffer.getvalue()[cursor:])
        return messages

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (8):**
- `GatewayControl`: Base class for gateway control messages.
- `Greeting`: A greeting message is sent by the gateway upon connection.
- `ChallengeRequest`: A challenge request is sent by the gateway upon connection.
- `AuthenticationResponse`: An authentication response is sent by the gateway after a valid
    authentication request is sent t
- `AuthenticationRequest`: An authentication request is sent to the gateway after a challenge response
    is received.

    Th
- `SubscriptionRequest`: A subscription request is sent to the gateway upon request from the client.
- `SessionStart`: A session start message is sent to the gateway upon request from the
    client.
- `GatewayDecoder`: Decoder for gateway control messages.

**Functions (8):**
- `parse`: Parse a message of type `T` from a string.

        Parameters
        ----------
        line : str
- `__str__`: Function definition
- `__bytes__`: Function definition
- `parse_gateway_message`: Parse a gateway message from a string.

    Returns
    -------
    GatewayControl

    Raises
    -
- `__init__`: Function definition
- `buffer`: The internal buffer for decoding messages.

        Returns
        -------
        BytesIO
- `write`: Write data to the decoder's buffer. This will make the data available
        for decoding.

       
- `decode`: Decode messages from the decoder's buffer. This will consume decoded
        data from the buffer.



**Dependencies:** 12 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
import dataclasses
import logging
from io import BytesIO
from operator import attrgetter
from typing import SupportsBytes
from typing import TypeVar
from databento_dbn import Encoding
from databento_dbn import Schema
from databento_dbn import SType
from databento.common.publishers import Dataset
from databento.common.system import USER_AGENT
```

### Classes

#### 1. `GatewayControl`

**Description:**
Base class for gateway control messages.

#### 2. `Greeting`

**Description:**
A greeting message is sent by the gateway upon connection.

#### 3. `ChallengeRequest`

**Description:**
A challenge request is sent by the gateway upon connection.

#### 4. `AuthenticationResponse`

**Description:**
An authentication response is sent by the gateway after a valid
    authentication request is sent to the gateway.

#### 5. `AuthenticationRequest`

**Description:**
An authentication request is sent to the gateway after a challenge response
    is received.

    This is required to authenticate a user.

#### 6. `SubscriptionRequest`

**Description:**
A subscription request is sent to the gateway upon request from the client.

#### 7. `SessionStart`

**Description:**
A session start message is sent to the gateway upon request from the
    client.

#### 8. `GatewayDecoder`

**Description:**
Decoder for gateway control messages.

### Functions

#### 1. `parse`

**Signature:**
```python
def parse(cls: type[T], line: str | bytes) -> T
```

**Description:**
Parse a message of type `T` from a string.

        Parameters
        ----------
        line : str | bytes
            The data to parse into a GatewayControl message.

        Returns
        -------
        T

        Raises
        ------
        ValueError
            If the line fails to parse.

#### 2. `__str__`

**Signature:**
```python
def __str__(self) -> str
```

**Description:** Function `__str__` (no docstring provided)

#### 3. `__bytes__`

**Signature:**
```python
def __bytes__(self) -> bytes
```

**Description:** Function `__bytes__` (no docstring provided)

#### 4. `parse_gateway_message`

**Signature:**
```python
def parse_gateway_message(line: str) -> GatewayControl
```

**Description:**
Parse a gateway message from a string.

    Returns
    -------
    GatewayControl

    Raises
    ------
    ValueError
        If `line` is not a parsible GatewayControl message.

#### 5. `__init__`

**Signature:**
```python
def __init__(self) -> None
```

**Description:** Function `__init__` (no docstring provided)

#### 6. `buffer`

**Signature:**
```python
def buffer(self) -> BytesIO
```

**Description:**
The internal buffer for decoding messages.

        Returns
        -------
        BytesIO

#### 7. `write`

**Signature:**
```python
def write(self, data: bytes) -> None
```

**Description:**
Write data to the decoder's buffer. This will make the data available
        for decoding.

        Parameters
        ----------
        data : bytes
            The data to write.

#### 8. `decode`

**Signature:**
```python
def decode(self) -> list[GatewayControl]
```

**Description:**
Decode messages from the decoder's buffer. This will consume decoded
        data from the buffer.

        Returns
        -------
        list[GatewayControl]

### Constants

- `T`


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
- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/common/system.py](../../databento/common/system.py)
- [tests/**/test_gateway.py](../../tests/**/test_gateway.py)

### Folder Context

This file is part of the `databento/live` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_gateway.py`
- `tests/**/test_*gateway*.py`

Run all tests:
```bash
pytest
```


---
