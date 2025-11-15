# Keywords: databento/historical/api/metadata.py

**Total Keywords Extracted:** 49
**Source File:** [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

## Classs

### `MetadataHttpAPI`

**Type:** class

**Context:** Provides request methods for the metadata HTTP API endpoints.

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

## Functions

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `get_billable_size`

**Type:** function

**Context:** Request the billable uncompressed raw binary size for historical
        streaming or batched files from Databento.

        Makes a GET `/metadata.get_billable_size` HTTP request.

        Parameters

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `get_cost`

**Type:** function

**Context:** Request the cost in US dollars for historical streaming or batched
        files from Databento.

        Makes a `GET /metadata.get_cost` HTTP request.

        Parameters
        ----------
        

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `get_dataset_condition`

**Type:** function

**Context:** Get the per date dataset conditions from Databento.

        Makes a `GET /metadata.get_dataset_condition` HTTP request.

        Use this method to discover data availability and quality.

        Pa

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `get_dataset_range`

**Type:** function

**Context:** Request the available range for the dataset given the user's
        entitlements.

        Makes a GET `/metadata.get_dataset_range` HTTP request.

        Parameters
        ----------
        datas

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `get_record_count`

**Type:** function

**Context:** Request the count of data records from Databento.

        Makes a GET `/metadata.get_record_count` HTTP request.

        Parameters
        ----------
        dataset : Dataset or str
            Th

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `list_datasets`

**Type:** function

**Context:** Request all available dataset codes from Databento.

        Makes a `GET /metadata.list_datasets` HTTP request.

        Use this method to list the available dataset _codes (string identifiers), so 

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `list_fields`

**Type:** function

**Context:** List all fields for a particular schema and encoding from Databento.

        Makes a `GET /metadata.list_fields` HTTP request.

        Parameters
        ----------
        schema : Schema or str {'

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `list_publishers`

**Type:** function

**Context:** Request all publishers from Databento.

        Makes a `GET /metadata.list_publishers` HTTP request.

        Use this method to list the details of publishers, including their dataset and venue mapp

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `list_schemas`

**Type:** function

**Context:** Request all available data schemas from Databento.

        Makes a `GET /metadata.list_schemas` HTTP request.

        Parameters
        ----------
        dataset : Dataset or str
            The d

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `list_unit_prices`

**Type:** function

**Context:** List unit prices for each feed mode and data schema in US dollars per
        gigabyte.

        Makes a `GET /metadata.list_unit_prices` HTTP request.

        Parameters
        ----------
        d

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

## Imports

### `API_VERSION`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `BentoHttpAPI`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Encoding`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `FeedMode`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Response`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `date`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `datetime_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `http`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `optional_date_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `optional_datetime_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `optional_symbols_list_to_list`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `parsing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `requests`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `validate_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `validate_semantic_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

## Type Hints

### `Timestamp`

**Type:** type_hint

**Context:** Type annotation: pd.Timestamp

**Documentation:** See [databento/historical/api/metadata.py](./metadata.py_docs.md)

---

