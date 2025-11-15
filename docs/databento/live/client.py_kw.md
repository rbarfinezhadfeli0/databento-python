# Keywords: databento/live/client.py

**Total Keywords Extracted:** 73
**Source File:** [databento/live/client.py](./client.py_docs.md)

---

## Classs

### `Live`

**Type:** class

**Context:** Class definition: Live

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `LiveIterator`

**Type:** class

**Context:** Iterator class for the `Live` client. Automatically starts the client when
    created and will stop it when destroyed. This provides context-manager-like
    behavior to for loops.

    Parameters
  

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

## Functions

### `__aiter__`

**Type:** function

**Context:** Function: __aiter__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__anext__`

**Type:** function

**Context:** Function: __anext__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__del__`

**Type:** function

**Context:** Function: __del__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__iter__`

**Type:** function

**Context:** Function: __iter__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__next__`

**Type:** function

**Context:** Function: __next__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `__repr__`

**Type:** function

**Context:** Function: __repr__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `add_callback`

**Type:** function

**Context:** Add a callback for handling records.

        Parameters
        ----------
        record_callback : Callable[[DBNRecord], None]
            A callback to register for handling live records as they a

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `add_reconnect_callback`

**Type:** function

**Context:** Add a callback for handling client reconnection events. This will only
        be called when using a reconnection policy other than
        `ReconnectPolicy.NONE` and if the session has been started 

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `add_stream`

**Type:** function

**Context:** Add an IO stream to write records to.

        Parameters
        ----------
        stream : IO[bytes] or PathLike[str] or str
            The IO stream to write to when handling live records as they

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `block_for_close`

**Type:** function

**Context:** Block until the session closes or a timeout is reached. A session will
        close after `Live.stop` is called or the remote gateway disconnects.

        If a `timeout` is specified, `Live.stop` wi

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `client`

**Type:** function

**Context:** Function: client

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `dataset`

**Type:** function

**Context:** Return the dataset for this live client. If no subscriptions have been
        made an empty string will be returned.

        Returns
        -------
        str

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `is_connected`

**Type:** function

**Context:** Return True if the live client is connected.

        Returns
        -------
        bool

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `key`

**Type:** function

**Context:** Returns the user API key for this live client.

        Returns
        -------
        str

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `port`

**Type:** function

**Context:** Return the port for this live client.

        Returns
        -------
        int

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `start`

**Type:** function

**Context:** Start the live client session.

        It is not necessary to call `Live.start` before iterating a `Live` client and doing so will result in an error.

        Raises
        ------
        ValueErro

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `stop`

**Type:** function

**Context:** Stop the live client session as soon as possible. Once stopped, a
        client cannot be restarted.

        Raises
        ------
        ValueError
            If `Live.stop` is called before a co

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `subscribe`

**Type:** function

**Context:** Subscribe to a data stream. Multiple subscription requests can be made
        for a streaming session. Once one subscription has been made, future
        subscriptions must all belong to the same da

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `terminate`

**Type:** function

**Context:** Terminate the live client session and stop processing records as soon
        as possible.

        Raises
        ------
        ValueError
            If the client is not connected.

        See Al

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `ts_out`

**Type:** function

**Context:** Returns the value of the ts_out flag.

        Returns
        -------
        bool

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `wait_for_close`

**Type:** function

**Context:** Coroutine to wait until the session closes or a timeout is reached. A
        session will close after `Live.stop` is called or the remote gateway
        disconnects.

        If a `timeout` is speci

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

## Imports

### `ALL_SYMBOLS`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `BUCKET_ID_LENGTH`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `DEFAULT_REMOTE_PORT`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `ExceptionCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `IO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `LiveSession`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `PathLike`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `ReconnectCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `ReconnectPolicy`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `RecordCallback`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `SessionMetadata`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `asyncio`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `concurrent`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `cram`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `futures`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `live`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `optional_datetime_to_unix_nanoseconds`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `os`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `parsing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `queue`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `session`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `threading`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `validate_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `validate_semantic_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

## Type Hints

### `Callable`

**Type:** type_hint

**Context:** Type annotation: Callable[[DBNRecord]

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

### `Exception`

**Type:** type_hint

**Context:** Type annotation: Callable[[Exception]

**Documentation:** See [databento/live/client.py](./client.py_docs.md)

---

