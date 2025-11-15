# Keywords: tests/test_common_symbology.py

**Total Keywords Extracted:** 58
**Source File:** [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

## Classs

### `SymbolMapping`

**Type:** class

**Context:** A mapping from raw symbol to a collection of MappingIntervals.

    Attributes
    ----------
    raw_symbol: str
        The raw symbol.
    intervals: list[MappingInterval]
        The MappingInterv

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

## Functions

### `create_metadata`

**Type:** function

**Context:** Function: create_metadata

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `fixture_instrument_map`

**Type:** function

**Context:** Fixture for a simple InstrumentMap.

    Returns
    -------
    InstrumentMap

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_insert_symbology_json_mismatched_stypes`

**Type:** function

**Context:** Test setting JSON symbology data.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map`

**Type:** function

**Context:** Test the creation of an InstrumentMap.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_ignore_duplicate`

**Type:** function

**Context:** Test that a duplicate entry is not inserted into an InstrumentMap.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_json_file`

**Type:** function

**Context:** Test the insertion of a JSON file.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_json_str`

**Type:** function

**Context:** Test the insertion of a JSON symbology response.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_json_str_empty_mapping`

**Type:** function

**Context:** Test the insertion of an JSON symbology mapping.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_metadata`

**Type:** function

**Context:** Test the insertion of DBN Metadata.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_metadata_empty_mappings`

**Type:** function

**Context:** Test the insertion of DBN Metadata that contains an empty mapping.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_metadata_multiple_mappings`

**Type:** function

**Context:** Test the insertion of a DBN Metadata with multiple mapping for the same
    instrument_id.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbol_mapping_message`

**Type:** function

**Context:** Test the insertion of a SymbolMappingMessage.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbol_mapping_message_multiple_mappings`

**Type:** function

**Context:** Test the insertion of multiple SymbolMappingMsg object for the same
    instrument_id.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbol_mapping_message_v1`

**Type:** function

**Context:** Test the insertion of a SymbolMappingMessageV1.

    This is a legacy message.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response`

**Type:** function

**Context:** Test the insertion of a symbology responses.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response_empty_mapping`

**Type:** function

**Context:** Test the insertion of an empty symbology mapping.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response_invalid_response`

**Type:** function

**Context:** Test that an invalid symbology response raises a ValueError.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response_invalid_result_entry`

**Type:** function

**Context:** Test that an invalid symbology response entry raises a ValueError.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response_invalid_stype`

**Type:** function

**Context:** Test that a symbology response with no instrument_id mapping raises a
    ValueError.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_insert_symbology_response_multiple_mappings`

**Type:** function

**Context:** Test the insertion of multiple symbology responses for the same
    instrument_id.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_resolve_with_date`

**Type:** function

**Context:** Test that resolve accepts `datetime.date` objects.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_symbols_csv`

**Type:** function

**Context:** Test that a CSV file without mapped symbols is equivalent to a CSV file
    with mapped symbols after processing with map_symbols_csv.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `test_instrument_map_symbols_json`

**Type:** function

**Context:** Test that a JSON file without mapped symbols is equivalent to a JSON file
    with mapped symbols after processing with map_symbols_json.

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

## Imports

### `Callable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `DBNStore`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `InstrumentMap`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `MappingInterval`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Metadata`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `NamedTuple`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Sequence`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `SymbolMappingMsg`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `SymbolMappingMsgV1`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `UNDEF_TIMESTAMP`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `dbnstore`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `json`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `pytest`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `symbology`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

## Type Hints

### `Path`

**Type:** type_hint

**Context:** Type annotation: pathlib.Path

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

### `Timestamp`

**Type:** type_hint

**Context:** Type annotation: pd.Timestamp

**Documentation:** See [tests/test_common_symbology.py](./test_common_symbology.py_docs.md)

---

