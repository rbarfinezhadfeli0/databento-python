# Keywords: databento/common/symbology.py

**Total Keywords Extracted:** 46
**Source File:** [databento/common/symbology.py](./symbology.py_docs.md)

---

## Classs

### `InstrumentMap`

**Type:** class

**Context:** Class definition: InstrumentMap

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `MappingInterval`

**Type:** class

**Context:** Interval inside which a symbol is defined.

    Attributes
    ----------
    start_date: dt.date
        The start time of the interval.
    end_date: dt.date
        The end time of the interval (ex

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

## Functions

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `clear`

**Type:** function

**Context:** Clear all mapping data.

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `insert_json`

**Type:** function

**Context:** Insert JSON data from the `symbology.resolve` endpoint or a
        `symbology.json` file.

        Parameters
        ----------
        json_data : str | Mapping[str, Any] | TextIO
            The J

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `insert_metadata`

**Type:** function

**Context:** Insert mappings from DBN Metadata.

        Parameters
        ----------
        metadata : Metadata
            The DBN metadata.

        See Also
        --------
        insert_symbol_mapping_msg

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `insert_symbol_mapping_msg`

**Type:** function

**Context:** Insert mappings from a SymbolMappingMsg.

        Parameters
        ----------
        msg : SymbolMappingMsg
            The SymbolMappingMsg to insert a mapping from.

        See Also
        ----

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `map_symbols_csv`

**Type:** function

**Context:** Use the loaded symbology data to map a symbols column onto an existing
        CSV file. The result is written to `out_file`.

        Parameters
        ----------
        csv_file: PathLike[str] | s

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `map_symbols_json`

**Type:** function

**Context:** Use the loaded symbology data to insert a symbols key into records of
        an existing JSON file. The result is written to `out_file`.

        Parameters
        ----------
        json_file: Path

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

## Imports

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `ClassVar`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `Mapping`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `Metadata`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `NamedTuple`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `Path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `PathLike`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `SymbolMappingMsg`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `SymbolMappingMsgV1`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `TextIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `TextIOWrapper`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `UNDEF_TIMESTAMP`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `bisect`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `csv`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `datetime_to_unix_nanoseconds`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `defaultdict`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `dt`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `functools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `json`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `os`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `parsing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/symbology.py](./symbology.py_docs.md)

---

