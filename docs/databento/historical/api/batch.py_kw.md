# Keywords: databento/historical/api/batch.py

**Total Keywords Extracted:** 78
**Source File:** [databento/historical/api/batch.py](./batch.py_docs.md)

---

## Classs

### `BatchHttpAPI`

**Type:** class

**Context:** Provides request methods for the batch HTTP API endpoints.

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `_BatchJob`

**Type:** class

**Context:** Helper class for downloading multiple batch files from a job.

    Supports sync and async downloads using a shared `ThreadPoolExecutor`.

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `_BatchJobFile`

**Type:** class

**Context:** Class definition: _BatchJobFile

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

## Functions

### `__init__`

**Type:** function

**Context:** Function: __init__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `download`

**Type:** function

**Context:** Function: download

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `download_async`

**Type:** function

**Context:** Function: download_async

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `list_files`

**Type:** function

**Context:** Request details of all files for a specific batch job.

        Makes a `GET /batch.list_files` HTTP request.

        Parameters
        ----------
        job_id : str
            The batch job iden

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `list_jobs`

**Type:** function

**Context:** Request all batch job details for the user account.

        The job details will be sorted in order of `ts_received`.

        Makes a `GET /batch.list_jobs` HTTP request.

        Parameters
       

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `submit_job`

**Type:** function

**Context:** Request a new time series data batch download from Databento.

        Makes a `POST /batch.submit_job` HTTP request.

        Parameters
        ----------
        dataset : Dataset or str
          

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

## Imports

### `API_VERSION`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `BentoError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `BentoHttpAPI`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `BentoHttpError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `BentoWarning`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `ClassVar`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Compression`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Dataset`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Delivery`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Encoding`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Final`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `HTTPBasicAuth`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `HTTP_STREAMING_READ_SIZE`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `PathLike`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Schema`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `SplitDuration`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `ThreadPoolExecutor`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `as_completed`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `asyncio`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `auth`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `check_http_error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `concurrent`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `dataclass`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `dataclasses`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `date`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `datetime_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `error`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `futures`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `hashlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `http`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `logging`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `optional_datetime_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `optional_values_list_to_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `os`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `parsing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `publishers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `requests`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `sleep`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `symbols_list_to_list`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `time`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `validate_enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `validate_path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `validate_semantic_string`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `warnings`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `zipfile`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

## Type Hints

### `The`

**Type:** type_hint

**Context:** Type annotation: _BatchDownloadFile
            The batch download URL for the zipfile

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `Timestamp`

**Type:** type_hint

**Context:** Type annotation: pd.Timestamp

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

### `URL`

**Type:** type_hint

**Context:** Type annotation: _BatchDownloadFile
            The batch download URL for the zipfile

**Documentation:** See [databento/historical/api/batch.py](./batch.py_docs.md)

---

