# Documentation: tests

---

## Overview

Test suite containing unit tests and integration tests for the databento library.


### Test Organization

Tests are organized to mirror the source code structure:

- Unit tests for each module (test_*.py)
- Integration tests with mock servers
- Test data files for validation
- Fixtures and shared test utilities (conftest.py)

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_historical_batch.py

# Run with coverage
pytest --cov=databento
```

### Contents

- **Documented Files**: 27
- **Subfolders**: 2

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [conftest.py](./conftest.py_docs.md)
- [test_bento_compression.py](./test_bento_compression.py_docs.md)
- [test_bento_data_source.py](./test_bento_data_source.py_docs.md)
- [test_common_cram.py](./test_common_cram.py_docs.md)
- [test_common_enums.py](./test_common_enums.py_docs.md)
- [test_common_iterator.py](./test_common_iterator.py_docs.md)
- [test_common_parsing.py](./test_common_parsing.py_docs.md)
- [test_common_symbology.py](./test_common_symbology.py_docs.md)
- [test_common_validation.py](./test_common_validation.py_docs.md)
- [test_historical_batch.py](./test_historical_batch.py_docs.md)
- [test_historical_bento.py](./test_historical_bento.py_docs.md)
- [test_historical_client.py](./test_historical_client.py_docs.md)
- [test_historical_data.py](./test_historical_data.py_docs.md)
- [test_historical_error.py](./test_historical_error.py_docs.md)
- [test_historical_metadata.py](./test_historical_metadata.py_docs.md)
- [test_historical_timeseries.py](./test_historical_timeseries.py_docs.md)
- [test_historical_warnings.py](./test_historical_warnings.py_docs.md)
- [test_live_client.py](./test_live_client.py_docs.md)
- [test_live_client_reconnect.py](./test_live_client_reconnect.py_docs.md)

... and 7 more files

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)

