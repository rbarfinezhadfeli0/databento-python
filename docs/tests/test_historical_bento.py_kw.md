# Keywords: tests/test_historical_bento.py

**Total Keywords Extracted:** 112
**Source File:** [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

## Functions

### `test_dbnstore_buffer_long`

**Type:** function

**Context:** Test that creating a DBNStore with excess bytes emits a BentoWarning when
    decoding.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_buffer_rewind`

**Type:** function

**Context:** Test that creating a DBNStore from a seekable buffer will rewind.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_buffer_short`

**Type:** function

**Context:** Test that creating a DBNStore with missing bytes emits a BentoWarning when
    decoding.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_compression_equality`

**Type:** function

**Context:** Test that a DBNStore constructed from compressed data contains the same
    records as an uncompressed version.

    Note that stub data is compressed with zstandard by default.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_given_initial_nbytes_returns_expected_metadata`

**Type:** function

**Context:** Function: test_dbnstore_given_initial_nbytes_returns_expected_metadata

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_iterable`

**Type:** function

**Context:** Tests the DBNStore iterable implementation to ensure records can be
    accessed by iteration.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_iterable_parallel`

**Type:** function

**Context:** Tests the DBNStore iterable implementation to ensure iterators are not
    stateful.

    For example, calling next() on one iterator does not affect another.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_iterate_truncated_dbn`

**Type:** function

**Context:** Function: test_dbnstore_iterate_truncated_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_iterate_truncated_live_dbn`

**Type:** function

**Context:** Function: test_dbnstore_iterate_truncated_live_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_repr`

**Type:** function

**Context:** Check that a more meaningful string is returned when calling `repr()` on a
    DBNStore.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_cannot_map_symbols_default_to_false`

**Type:** function

**Context:** Test that calling to_df with on a DBNStore with a stype_out other than
    'instrument_id' won't raise a ValueError if `map_symbols` is not explicitly
    set.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_truncated_dbn`

**Type:** function

**Context:** Function: test_dbnstore_to_df_truncated_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_truncated_live_dbn`

**Type:** function

**Context:** Function: test_dbnstore_to_df_truncated_live_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_count`

**Type:** function

**Context:** Test that calling to_df with count produces an identical result to without.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_count_empty`

**Type:** function

**Context:** Test that calling to_df on a DBNStore that contains no data with count set
    returns an iterator for one empty DataFrame.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_schema_empty`

**Type:** function

**Context:** Test that calling to_df on a DBNStore that contains no data of the
    specified schema returns an empty DataFrame.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_schema_live`

**Type:** function

**Context:** Test that calling to_df with schema produces a DataFrame for live data.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_timezone`

**Type:** function

**Context:** Test that setting the `tz` parameter in `DBNStore.to_df` converts all
    timestamp fields into the specified timezone.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_timezone_map_symbols`

**Type:** function

**Context:** Test that setting the `tz` parameter in `DBNStore.to_df` does not affect
    symbol mappings.

    This test relies on the offset of 'Pacific/Midway' being large
    enough to push records into the pr

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_df_with_timezone_pretty_ts_error`

**Type:** function

**Context:** Test that setting the `tz` parameter in `DBNStore.to_df` when `pretty_ts`
    is `False` causes an error.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_count`

**Type:** function

**Context:** Test that calling to_ndarray with count produces an identical result to
    without.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_count_empty`

**Type:** function

**Context:** Test that calling to_ndarray on a DBNStore that contains no data with count
    set returns an iterator for one empty ndarray.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_count_live`

**Type:** function

**Context:** Test that calling to_ndarray with count produces an identical result to
    without.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_schema`

**Type:** function

**Context:** Test that calling to_ndarray with schema produces an identical result to
    without.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_schema_empty`

**Type:** function

**Context:** Test that calling to_ndarray on a DBNStore that contains no data of the
    specified schema returns an empty DataFrame.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_schema_empty_live`

**Type:** function

**Context:** Test that a schema must be specified for live data.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_to_ndarray_with_schema_live`

**Type:** function

**Context:** Function: test_dbnstore_to_ndarray_with_schema_live

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_transcode_truncated_dbn`

**Type:** function

**Context:** Function: test_dbnstore_transcode_truncated_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_dbnstore_transcode_truncated_live_dbn`

**Type:** function

**Context:** Function: test_dbnstore_transcode_truncated_live_dbn

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_file_dbnstore_given_valid_path_initialized_expected_data`

**Type:** function

**Context:** Function: test_file_dbnstore_given_valid_path_initialized_expected_data

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_bytes_when_buffer_corrupted_raises_expected_exception`

**Type:** function

**Context:** Test that creating a DBNStore from an invalid DBN stream raises a
    BentoError.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_bytes_when_buffer_empty_raises_expected_exception`

**Type:** function

**Context:** Test that creating a DBNStore from an empty buffer raises a ValueError.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_file_given_various_paths_returns_expected_metadata`

**Type:** function

**Context:** Function: test_from_file_given_various_paths_returns_expected_metadata

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_file_when_buffer_corrupted_raises_expected_exception`

**Type:** function

**Context:** Test that creating a DBNStore from an invalid DBN file raises a BentoError.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_file_when_file_empty_raises_expected_exception`

**Type:** function

**Context:** Test that creating a DBNStore from an empty file raises a ValueError.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_from_file_when_not_exists_raises_expected_exception`

**Type:** function

**Context:** Function: test_from_file_when_not_exists_raises_expected_exception

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_iterator_produces_expected_data`

**Type:** function

**Context:** Function: test_iterator_produces_expected_data

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbo_to_csv_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbo_to_csv_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbo_to_json_with_all_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbo_to_json_with_all_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbo_to_json_with_no_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbo_to_json_with_no_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbp_1_to_csv_with_all_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbp_1_to_csv_with_all_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbp_1_to_csv_with_no_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbp_1_to_csv_with_no_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbp_1_to_json_with_all_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbp_1_to_json_with_all_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_mbp_1_to_json_with_no_options_writes_expected_file_to_disk`

**Type:** function

**Context:** Function: test_mbp_1_to_json_with_no_options_writes_expected_file_to_disk

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_read_dbn_alias`

**Type:** function

**Context:** Function: test_read_dbn_alias

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_replay_with_stub_data_record_passes_to_callback`

**Type:** function

**Context:** Function: test_replay_with_stub_data_record_passes_to_callback

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_sources_metadata_returns_expected_json_as_dict`

**Type:** function

**Context:** Function: test_sources_metadata_returns_expected_json_as_dict

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_csv_exclusive`

**Type:** function

**Context:** Test that the exclusive write mode correctly rejects an existing file path.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_csv_overwrite`

**Type:** function

**Context:** Test that the default write mode allows files to be overwritten.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_across_schemas_returns_identical_dimension_dfs`

**Type:** function

**Context:** Function: test_to_df_across_schemas_returns_identical_dimension_dfs

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_mbo_data_returns_expected_record`

**Type:** function

**Context:** Function: test_to_df_with_mbo_data_returns_expected_record

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_pretty_ts_converts_timestamps_as_expected`

**Type:** function

**Context:** Function: test_to_df_with_pretty_ts_converts_timestamps_as_expected

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_price_type_handles_null`

**Type:** function

**Context:** Function: test_to_df_with_price_type_handles_null

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_price_type_invalid`

**Type:** function

**Context:** Function: test_to_df_with_price_type_invalid

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_price_type_with_various_schemas_converts_prices_as_expected`

**Type:** function

**Context:** Function: test_to_df_with_price_type_with_various_schemas_converts_prices_as_expected

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_df_with_stub_ohlcv_data_returns_expected_record`

**Type:** function

**Context:** Function: test_to_df_with_stub_ohlcv_data_returns_expected_record

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_file_compression`

**Type:** function

**Context:** Test that specifying a compression for DBNStore.to_file writes the desired
    compression mode.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_file_exclusive`

**Type:** function

**Context:** Test that the exclusive write mode correctly rejects an existing file path.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_file_overwrite`

**Type:** function

**Context:** Test that the default write mode allows files to be overwritten.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_file_persists_to_disk`

**Type:** function

**Context:** Test the DBNStore.to_file writes files to disk.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_json_exclusive`

**Type:** function

**Context:** Test that the exclusive write mode correctly rejects an existing file path.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_json_overwrite`

**Type:** function

**Context:** Test that the default write mode allows files to be overwritten.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_ndarray_with_stub_data_returns_expected_array`

**Type:** function

**Context:** Function: test_to_ndarray_with_stub_data_returns_expected_array

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_parquet`

**Type:** function

**Context:** Function: test_to_parquet

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_parquet_exclusive`

**Type:** function

**Context:** Test that the exclusive write mode correctly rejects an existing file path.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_parquet_kwargs`

**Type:** function

**Context:** Function: test_to_parquet_kwargs

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `test_to_parquet_overwrite`

**Type:** function

**Context:** Test that the default write mode allows files to be overwritten.

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

## Imports

### `Any`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `BentoWarning`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `BytesIO`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Callable`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Compression`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `DBNStore`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Literal`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `MBOMsg`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `MagicMock`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Path`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `SCHEMA_STRUCT_MAP`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `dbnstore`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `decimal`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `dt`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `mock`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `np`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `numpy`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `pytest`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `pytz`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `unittest`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `zstandard`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

## Type Hints

### `DataFrame`

**Type:** type_hint

**Context:** Type annotation: list[pd.DataFrame]

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

### `MonkeyPatch`

**Type:** type_hint

**Context:** Type annotation: pytest.MonkeyPatch

**Documentation:** See [tests/test_historical_bento.py](./test_historical_bento.py_docs.md)

---

