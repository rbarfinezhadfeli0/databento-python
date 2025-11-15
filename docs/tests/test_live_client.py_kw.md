# Keywords: tests/test_live_client.py

**Total Keywords Extracted:** 103
**Source File:** [tests/test_live_client.py](./test_live_client.py_docs.md)

---

## Functions

### `callback`

**Type:** function

**Context:** Function: callback

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `cb_sub`

**Type:** function

**Context:** Function: cb_sub

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_add_callback`

**Type:** function

**Context:** Test that calling add_callback adds that callback to the client.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_add_stream`

**Type:** function

**Context:** Test that calling add_stream adds that stream to the client.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_add_stream_invalid`

**Type:** function

**Context:** Test that passing a non-writable stream to add_stream raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_add_stream_path_directory`

**Type:** function

**Context:** Test that passing a path to a directory raises an OSError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_async_iteration`

**Type:** function

**Context:** Test async-iteration of DBN records.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_async_iteration_after_start`

**Type:** function

**Context:** Test that async-iterating the Live client after it is started raises a
    ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_async_iteration_backpressure`

**Type:** function

**Context:** Test that a full queue disables reading on the transport but will resume it
    when the queue is depleted when iterating asynchronously.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_async_iteration_dropped`

**Type:** function

**Context:** Test that an artificially small queue size will not drop messages when
    full.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_async_iteration_stop`

**Type:** function

**Context:** Test that stopping in the middle of iteration does not prevent iterating
    the queue to completion.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_block_for_close`

**Type:** function

**Context:** Test that block_for_close unblocks when the connection is closed.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_block_for_close_timeout`

**Type:** function

**Context:** Test that block_for_close terminates the session when the timeout is
    reached.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_block_for_close_timeout_stream`

**Type:** function

**Context:** Test that block_for_close flushes user streams on timeout.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_callback`

**Type:** function

**Context:** Test callback dispatch of DBN records.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_callback_exception_handler`

**Type:** function

**Context:** Test exceptions that occur during callbacks are dispatched to the assigned
    exception handler.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_callback_with_reuse`

**Type:** function

**Context:** Test that the client can be reused with a callback.

    That callback should emit every record, but needs to be re-added.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connect_auth`

**Type:** function

**Context:** Test the live sent a correct AuthenticationRequest message after
    connecting.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connect_auth_two_clients`

**Type:** function

**Context:** Test the live sent a correct AuthenticationRequest message after connecting
    two distinct clients.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connect_auth_with_heartbeat_interval`

**Type:** function

**Context:** Test that setting `heartbeat_interval_s` on a Live client sends that field
    to the gateway.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connection_cram_failure`

**Type:** function

**Context:** Test that a failed auth message due to an incorrect CRAM raises a
    BentoError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connection_refused`

**Type:** function

**Context:** Test that a refused connection raises a BentoError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connection_reuse_cram_failure`

**Type:** function

**Context:** Test that a client with a failed connection can be reused.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_connection_timeout`

**Type:** function

**Context:** Test that a timeout raises a BentoError.

    Mock the create_connection function so that it never completes and
    set a timeout of 0.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_creation`

**Type:** function

**Context:** Test the live constructor and successful connection to the
    MockLiveServerInterface.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_disconnect`

**Type:** function

**Context:** Simulates a disconnection event with an exception.

    This tests that block_for_close properly raises a BentoError from
    the exception.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_disconnect_async`

**Type:** function

**Context:** Simulates a disconnection event with an exception.

    This tests that wait_for_close properly raises a BentoError from the
    exception.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_invalid_gateway`

**Type:** function

**Context:** Test that specifying an invalid gateway raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_invalid_port`

**Type:** function

**Context:** Test that specifying an invalid port raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_iteration_after_start`

**Type:** function

**Context:** Test that iterating the Live client after it is started raises a
    ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_iteration_with_reuse`

**Type:** function

**Context:** Test that the client can be reused while iterating.

    The iteration should yield every record.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_shutdown_remove_closed_stream`

**Type:** function

**Context:** Test that closed streams are removed upon disconnection.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_start`

**Type:** function

**Context:** Test the live sends a SesssionStart message upon calling start().

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_start_before_subscribe`

**Type:** function

**Context:** Test that calling start() before subscribe raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_start_twice`

**Type:** function

**Context:** Test that calling start() twice raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stop`

**Type:** function

**Context:** Test that calling start() and stop() appropriately update the client state.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stop_twice`

**Type:** function

**Context:** Test that calling stop() twice does not raise an exception.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stream_exception_handler`

**Type:** function

**Context:** Test exceptions that occur during stream writes are dispatched to the
    assigned exception handler.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stream_to_dbn`

**Type:** function

**Context:** Test that DBN data streamed by the MockLiveServerInterface is properly re-
    constructed client side.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stream_to_dbn_from_path`

**Type:** function

**Context:** Test that DBN data streamed by the MockLiveServerInterface is properly re-
    constructed client side when specifying a file as a path.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stream_to_dbn_with_tiny_buffer`

**Type:** function

**Context:** Test that DBN data streamed by the MockLiveServerInterface is properly re-
    constructed client side when using the small values for RECV_BUFFER_SIZE.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_stream_with_reuse`

**Type:** function

**Context:** Test that the client can be reused with an output stream.

    That output stream should be a valid DBN stream.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe`

**Type:** function

**Context:** Test various combination of subscription messages are serialized and
    correctly deserialized by the MockLiveServerInterface.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe_different_dataset`

**Type:** function

**Context:** Test that once a Live client is disconnected, it can be used with a
    different subscription dataset.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe_from_callback`

**Type:** function

**Context:** Test that `Live.subscribe` can be called from a callback.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe_large_symbol_list`

**Type:** function

**Context:** Test that sending a subscription with a large symbol list breaks that list
    up into multiple messages.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe_session_id`

**Type:** function

**Context:** Test that a session ID is assigned after the connection is authenticated.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscribe_snapshot`

**Type:** function

**Context:** Test that snapshot parameter is assigned correctly.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_subscription_with_snapshot_failed`

**Type:** function

**Context:** Test that an invalid snapshot subscription raises a ValueError.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_sync_iteration`

**Type:** function

**Context:** Test synchronous iteration of DBN records.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_terminate`

**Type:** function

**Context:** Test that terminate closes the connection.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_wait_for_close`

**Type:** function

**Context:** Test that wait_for_close unblocks when the connection is closed.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_wait_for_close_timeout`

**Type:** function

**Context:** Test that wait_for_close terminates the session when the timeout is
    reached.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `test_live_wait_for_close_timeout_stream`

**Type:** function

**Context:** Test that wait_for_close flushes user streams on timeout.

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

## Imports

### `ALL_SYMBOLS`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `BUCKET_ID_LENGTH`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `BytesIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Callable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `DBNStore`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Encoding`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `MagicMock`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `MockLiveServerInterface`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `SCHEMA_STRUCT_MAP`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `client`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `cram`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `dbnstore`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `def`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `fixture`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `gateway`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `live`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `mock`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `mockliveserver`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `protocol`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `pytest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `random`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `session`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `tests`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `unittest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `zstandard`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

## Type Hints

### `Exception`

**Type:** type_hint

**Context:** Type annotation: list[Exception]

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Live`

**Type:** type_hint

**Context:** Type annotation: client.Live

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `MonkeyPatch`

**Type:** type_hint

**Context:** Type annotation: pytest.MonkeyPatch

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `Path`

**Type:** type_hint

**Context:** Type annotation: pathlib.Path

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

### `S311`

**Type:** type_hint

**Context:** Type annotation: S311

**Documentation:** See [tests/test_live_client.py](./test_live_client.py_docs.md)

---

