# Keywords: databento/live/gateway.py

**Total Keywords Extracted:** 39
**Source File:** [databento/live/gateway.py](./gateway.py_docs.md)

---

## Classs

### `AuthenticationRequest`

**Type:** class

**Context:** An authentication request is sent to the gateway after a challenge response
    is received.

    This is required to authenticate a user.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `AuthenticationResponse`

**Type:** class

**Context:** An authentication response is sent by the gateway after a valid
    authentication request is sent to the gateway.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `ChallengeRequest`

**Type:** class

**Context:** A challenge request is sent by the gateway upon connection.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `GatewayControl`

**Type:** class

**Context:** Base class for gateway control messages.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `GatewayDecoder`

**Type:** class

**Context:** Decoder for gateway control messages.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `Greeting`

**Type:** class

**Context:** A greeting message is sent by the gateway upon connection.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `SessionStart`

**Type:** class

**Context:** A session start message is sent to the gateway upon request from the
    client.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `SubscriptionRequest`

**Type:** class

**Context:** A subscription request is sent to the gateway upon request from the client.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

## Functions

### `__bytes__`

**Type:** function

**Context:** Function: __bytes__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `__str__`

**Type:** function

**Context:** Function: __str__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `buffer`

**Type:** function

**Context:** The internal buffer for decoding messages.

        Returns
        -------
        BytesIO

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `decode`

**Type:** function

**Context:** Decode messages from the decoder's buffer. This will consume decoded
        data from the buffer.

        Returns
        -------
        list[GatewayControl]

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `parse`

**Type:** function

**Context:** Parse a message of type `T` from a string.

        Parameters
        ----------
        line : str | bytes
            The data to parse into a GatewayControl message.

        Returns
        -----

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `parse_gateway_message`

**Type:** function

**Context:** Parse a gateway message from a string.

    Returns
    -------
    GatewayControl

    Raises
    ------
    ValueError
        If `line` is not a parsible GatewayControl message.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `write`

**Type:** function

**Context:** Write data to the decoder's buffer. This will make the data available
        for decoding.

        Parameters
        ----------
        data : bytes
            The data to write.

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

## Constants

### `T`

**Type:** constant

**Context:** Constant = TypeVar("T", bound="GatewayControl")

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

## Imports

### `BytesIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `Encoding`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `SupportsBytes`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `TypeVar`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `USER_AGENT`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `attrgetter`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `dataclasses`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `operator`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `system`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/gateway.py](./gateway.py_docs.md)

---

