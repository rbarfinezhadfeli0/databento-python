# Keywords: databento/live/session.py

**Total Keywords Extracted:** 74
**Source File:** [databento/live/session.py](./session.py_docs.md)

---

## Classs

### `DBNQueue`

**Type:** class

**Context:** Class definition: DBNQueue

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `LiveSession`

**Type:** class

**Context:** Class definition: LiveSession

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `SessionMetadata`

**Type:** class

**Context:** Container for session Metadata.

    Parameters
    ----------
    data : databento_dbn.Metadata, optional
        The encapsulated metadata.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `_SessionProtocol`

**Type:** class

**Context:** Class definition: _SessionProtocol

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

## Functions

### `__bool__`

**Type:** function

**Context:** Function: __bool__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `api_key`

**Type:** function

**Context:** Function: api_key

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `check`

**Type:** function

**Context:** Verify the Metadata is compatible with another Metadata message. This
        is used to ensure DBN streams are compatible with one another.

        Parameters
        ----------
        other : data

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `dataset`

**Type:** function

**Context:** Function: dataset

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `disable`

**Type:** function

**Context:** Disable the DBN queue for pushing.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `enable`

**Type:** function

**Context:** Enable the DBN queue for pushing.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_authenticated`

**Type:** function

**Context:** Return true if the session's connection is authenticated.

        Returns
        -------
        bool

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_disconnected`

**Type:** function

**Context:** Return true if the session's connection is closed.

        Returns
        -------
        bool

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_enabled`

**Type:** function

**Context:** Return True if the Queue will allow pushing; False otherwise.

        A queue should only be enabled when it has a consumer.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_full`

**Type:** function

**Context:** Return True when the queue has reached capacity; False otherwise.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_reading`

**Type:** function

**Context:** Return true if the session's connection is reading.

        Returns
        -------
        bool

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `is_streaming`

**Type:** function

**Context:** Return true if the session's connection has started streaming, false
        otherwise.

        Returns
        -------
        bool

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `put`

**Type:** function

**Context:** Put an item on the queue if the queue is enabled.

        Parameters
        ----------
        item: DBNRecord
            The DBNRecord to put into the queue
        block: bool, default True
     

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `put_nowait`

**Type:** function

**Context:** Put an item on the queue, if the queue is enabled, without blocking.

        Parameters
        ----------
        item: DBNRecord
            The DBNRecord to put into the queue

        Raises
    

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `received_metadata`

**Type:** function

**Context:** Function: received_metadata

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `received_record`

**Type:** function

**Context:** Function: received_record

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `resume_reading`

**Type:** function

**Context:** Resume reading from the connection.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `start`

**Type:** function

**Context:** Send the start message on the current connection.

        Raises
        ------
        ValueError
            If there is no connection.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `stop`

**Type:** function

**Context:** Stop the current connection.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `subscribe`

**Type:** function

**Context:** Send a subscription request on the current connection. This will create
        a new connection if there is no active connection to the gateway.

        Parameters
        ----------
        dataset

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `terminate`

**Type:** function

**Context:** Function: terminate

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `ts_out`

**Type:** function

**Context:** Function: ts_out

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `wait_for_close`

**Type:** function

**Context:** Coroutine to wait for the current connection to disconnect and for all
        records to be processed.

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

## Imports

### `ALL_SYMBOLS`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `DatabentoLiveProtocol`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `ExceptionCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Final`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `IO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `ReconnectCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `ReconnectPolicy`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `RecordCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `SubscriptionRequest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `asyncio`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `dataclasses`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `functools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `gateway`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `live`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `partial`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `protocol`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `queue`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `struct`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `threading`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

## Type Hints

### `AbstractEventLoop`

**Type:** type_hint

**Context:** Type annotation: asyncio.AbstractEventLoop

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Metadata`

**Type:** type_hint

**Context:** Type annotation: databento_dbn.Metadata

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

### `Timestamp`

**Type:** type_hint

**Context:** Type annotation: pd.Timestamp

**Documentation:** See [databento/live/session.py](./session.py_docs.md)

---

