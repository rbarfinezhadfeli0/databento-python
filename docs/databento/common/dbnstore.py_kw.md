# Keywords: databento/common/dbnstore.py

**Total Keywords Extracted:** 117
**Source File:** [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

## Classs

### `DBNStore`

**Type:** class

**Context:** A container for Databento Binary Encoding (DBN) data.

    Attributes
    ----------
    compression : Compression
        The data compression format (if any).
    dataset : str
        The dataset c

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DataFrameIterator`

**Type:** class

**Context:** Iterator for DataFrames that supports batching and column formatting for
    DBN records.

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DataSource`

**Type:** class

**Context:** Abstract base class for backing DBNStore instances with data.

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `FileDataSource`

**Type:** class

**Context:** A file-backed data source for a DBNStore object.

    Attributes
    ----------
    name : str
        The name of the file.
    nbytes : int
        The size of the data in bytes; equal to the file s

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `MemoryDataSource`

**Type:** class

**Context:** A memory-backed data source for a DBNStore object.

    Attributes
    ----------
    name : str
        The repr of the source object.
    nbytes : int
        The size of the data in bytes.
    read

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `NDArrayBytesIterator`

**Type:** class

**Context:** Iterator for heterogeneous streams of DBN records.

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `NDArrayIterator`

**Type:** class

**Context:** Class definition: NDArrayIterator

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `NDArrayStreamIterator`

**Type:** class

**Context:** Iterator for homogeneous byte streams of DBN records.

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

## Functions

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `__iter__`

**Type:** function

**Context:** Function: __iter__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `__repr__`

**Type:** function

**Context:** Function: __repr__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `compression`

**Type:** function

**Context:** Return the data compression format (if any). This is determined by
        inspecting the data.

        Returns
        -------
        Compression

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `dataset`

**Type:** function

**Context:** Return the dataset code.

        Returns
        -------
        str

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `from_bytes`

**Type:** function

**Context:** Load the data from a raw bytes.

        Parameters
        ----------
        data : BytesIO or bytes
            The bytes to read from.

        Returns
        -------
        DBNStore

        Ra

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `from_file`

**Type:** function

**Context:** Load the data from a DBN file at the given path.

        Parameters
        ----------
        path : PathLike[str] or str
            The path to read from.

        Returns
        -------
        

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `insert_symbology_json`

**Type:** function

**Context:** Insert the given JSON data obtained from the `symbology.resolve`
        endpoint or a `symbology.json` file.

        Parameters
        ----------
        json_data : str | Mapping[str, Any] | TextI

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `is_dbn`

**Type:** function

**Context:** Determine if an `IO[bytes]` reader contains dbn data.

    Parameters
    ----------
    reader : IO[bytes]
        The data to check.

    Returns
    -------
    bool

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `is_zstandard`

**Type:** function

**Context:** Determine if an `IO[bytes]` reader contains zstandard compressed data.

    Parameters
    ----------
    reader : IO[bytes]
        The data to check.

    Returns
    -------
    bool

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `mappings`

**Type:** function

**Context:** Return the symbology mappings for the data.

        Returns
        -------
        dict[str, list[dict[str, Any]]]

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `metadata`

**Type:** function

**Context:** Return the metadata for the data.

        Returns
        -------
        Metadata

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `name`

**Type:** function

**Context:** Return the name of the source buffer. Equivalent to `repr` of the
        input.

        Returns
        -------
        str

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `nbytes`

**Type:** function

**Context:** Return the size of the data in bytes.

        Returns
        -------
        int

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `path`

**Type:** function

**Context:** Return the path to the file.

        Returns
        -------
        pathlib.Path

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `raw`

**Type:** function

**Context:** Return the raw data from the I/O stream.

        Returns
        -------
        bytes

        See Also
        --------
        DBNStore.reader

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `reader`

**Type:** function

**Context:** Return an I/O reader for the DBN records.

        Returns
        -------
        IO[bytes]

        See Also
        --------
        DBNStore.raw

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `replay`

**Type:** function

**Context:** Replay data by passing records sequentially to the given callback.

        Parameters
        ----------
        callback : callable
            The callback to the data handler.

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `request_full_definitions`

**Type:** function

**Context:** Request full instrument definitions based on the metadata properties.

        Makes a `GET /timeseries.get_range` HTTP request.

        Parameters
        ----------
        client : Historical
    

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `request_symbology`

**Type:** function

**Context:** Request symbology resolution based on the metadata properties.

        Makes a `GET /symbology.resolve` HTTP request.

        Current symbology mappings from the metadata are also available by
     

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `stype_out`

**Type:** function

**Context:** Return the query output symbology type for the data.

        Returns
        -------
        SType

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `symbology`

**Type:** function

**Context:** Return the symbology resolution mappings for the data.

        Returns
        -------
        dict[str, Any]

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `symbols`

**Type:** function

**Context:** Return the query symbols for the data.

        Returns
        -------
        list[str]

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_csv`

**Type:** function

**Context:** Function: to_csv

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_df`

**Type:** function

**Context:** Function: to_df

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_file`

**Type:** function

**Context:** Function: to_file

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_json`

**Type:** function

**Context:** Function: to_json

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_ndarray`

**Type:** function

**Context:** Function: to_ndarray

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `to_parquet`

**Type:** function

**Context:** Function: to_parquet

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

## Imports

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `BentoWarning`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `BinaryIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `BufferedReader`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `BytesIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Callable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Compression`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DBNDecoder`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DBNRecord`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DEFINITION_TYPE_MAX_MAP`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Default`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Encoding`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `FIXED_PRICE_SCALE`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Final`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Generator`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `IO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `InstrumentDefMsg`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `InstrumentDefMsgV1`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `InstrumentMap`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Iterator`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Literal`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Mapping`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `MappingIntervalDict`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Metadata`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `PathLike`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `PriceType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Protocol`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `RType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `SCHEMA_STRUCT_MAP`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `SCHEMA_STRUCT_MAP_V1`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `TYPE_CHECKING`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `TextIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Transcoder`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `UNDEF_PRICE`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `VersionUpgradePolicy`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `decimal`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `itertools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `np`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `numpy`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `os`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `overload`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pa`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `parquet`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pq`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pyarrow`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `pytz`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `types`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `validate_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `validate_file_write_path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `validate_maybe_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `warnings`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `zstandard`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

## Type Hints

### `BaseTzInfo`

**Type:** type_hint

**Context:** Type annotation: pytz.BaseTzInfo or str

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DTypeLike`

**Type:** type_hint

**Context:** Type annotation: np.typing.DTypeLike

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `DataFrame`

**Type:** type_hint

**Context:** Type annotation: pd.DataFrame

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `Historical`

**Type:** type_hint

**Context:** Type annotation: Historical

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

### `None`

**Type:** type_hint

**Context:** Type annotation: None

**Documentation:** See [databento/common/dbnstore.py](./dbnstore.py_docs.md)

---

