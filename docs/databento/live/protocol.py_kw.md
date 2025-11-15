# Keywords: databento/live/protocol.py

**Total Keywords Extracted:** 60
**Source File:** [databento/live/protocol.py](./protocol.py_docs.md)

---

## Classs

### `DatabentoLiveProtocol`

**Type:** class

**Context:** A BufferedProtocol implementation for the Databento live subscription
    gateway. This protocol will handle all gateway control messaging.

    This class can be used directly with `asyncio.loop.crea

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

## Functions

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `buffer_updated`

**Type:** function

**Context:** Override of `buffer_updated`.

        See Also
        --------
        asycnio.BufferedProtocol.buffer_updated

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `connection_lost`

**Type:** function

**Context:** Override of `connection_lost`.

        See Also
        --------
        asycnio.BufferedProtocol.connection_lost

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `connection_made`

**Type:** function

**Context:** Override of `connection_made`.

        See Also
        --------
        asycnio.BufferedProtocol.connection_made

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `get_buffer`

**Type:** function

**Context:** Override of `get_buffer`.

        See Also
        --------
        asycnio.BufferedProtocol.get_buffer

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `is_streaming`

**Type:** function

**Context:** True if the session has started streaming. This occurs when the
        SessionStart message is sent to the gateway.

        Returns
        -------
        bool

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `received_metadata`

**Type:** function

**Context:** Call when the protocol receives a Metadata header. This is always sent
        by the gateway before any data records.

        Parameters
        ----------
        metadata : databento_dbn.Metadata

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `received_record`

**Type:** function

**Context:** Handle when the protocol receives a data record.

        Parameters
        ----------
        record : DBNRecord

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `start`

**Type:** function

**Context:** Send SessionStart to the gateway.

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `subscribe`

**Type:** function

**Context:** Send a SubscriptionRequest to the gateway. Returns a list of all
        subscription requests sent to the gateway.

        Parameters
        ----------
        schema : Schema or str
            Th

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

## Imports

### `ALL_SYMBOLS`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `AuthenticationRequest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `AuthenticationResponse`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `ChallengeRequest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Final`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `GatewayControl`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `GatewayDecoder`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Greeting`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Metadata`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `SessionStart`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `SubscriptionRequest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `VersionUpgradePolicy`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `asyncio`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `chunk`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `cram`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `functools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `gateway`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `iterator`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `live`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `optional_datetime_to_unix_nanoseconds`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `parsing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `singledispatchmethod`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `symbols_list_to_list`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `validate_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `validate_semantic_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

## Type Hints

### `BaseTransport`

**Type:** type_hint

**Context:** Type annotation: asyncio.BaseTransport

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `Future`

**Type:** type_hint

**Context:** Type annotation: asyncio.Future[None]

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

### `None`

**Type:** type_hint

**Context:** Type annotation: asyncio.Future[None]

**Documentation:** See [databento/live/protocol.py](./protocol.py_docs.md)

---

