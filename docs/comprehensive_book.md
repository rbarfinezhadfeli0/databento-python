# Databento Python Library - Comprehensive Book

**Generated**: 2025-11-15 12:56:28

---

# Table of Contents

1. [Introduction](#introduction)
2. [Repository Overview](#repository-overview)
3. [.github](#.github)
4. [databento](#databento)
5. [examples](#examples)
6. [notebooks](#notebooks)
7. [scripts](#scripts)
8. [tests](#tests)
9. [.github/workflows](#.github-workflows)
10. [databento/common](#databento-common)
11. [databento/historical](#databento-historical)
12. [databento/live](#databento-live)
13. [databento/reference](#databento-reference)
14. [tests/data](#tests-data)
15. [tests/mockliveserver](#tests-mockliveserver)
16. [databento/historical/api](#databento-historical-api)
17. [databento/reference/api](#databento-reference-api)
18. [tests/data/REFERENCE](#tests-data-REFERENCE)

---

# Introduction

This book provides comprehensive documentation for the databento-python repository. It is automatically generated from the source code and includes detailed information about every module, class, function, and file.

# Repository Overview

---

## Overview

Root directory containing the main databento-python repository documentation.


### About Databento

Databento provides historical and live market data through a Python client library. This repository contains
the official Python client for accessing Databento's data APIs.

### Repository Structure

The repository is organized into several key directories:

- **databento/**: Main library source code
- **tests/**: Comprehensive test suite
- **examples/**: Usage examples and tutorials
- **notebooks/**: Interactive Jupyter notebooks
- **scripts/**: Build and development scripts

### Key Features

- **Historical Data**: Access to historical market data through batch and timeseries APIs
- **Live Streaming**: Real-time market data streaming with automatic reconnection
- **Reference Data**: Corporate actions, security master data, and adjustment factors
- **Type Safety**: Full type hints and runtime validation
- **Async Support**: Asynchronous APIs for efficient data streaming

### Contents

- **Documented Files**: 9
- **Subfolders**: 6

### Files in This Folder

- [.gitattributes](./.gitattributes_docs.md)
- [.gitignore](./.gitignore_docs.md)
- [CHANGELOG.md](./CHANGELOG.md_docs.md)
- [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md_docs.md)
- [CONTRIBUTING.md](./CONTRIBUTING.md_docs.md)
- [LICENSE](./LICENSE_docs.md)
- [README.md](./README.md_docs.md)
- [pyproject.toml](./pyproject.toml_docs.md)
- [repo_book_generator.py](./repo_book_generator.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



# Chapter 3: .github

---

## Overview

GitHub configuration files including workflows and templates.


### Contents

- **Documented Files**: 2
- **Subfolders**: 1

### Files in This Folder

- [ISSUE_TEMPLATE.md](./ISSUE_TEMPLATE.md_docs.md)
- [PULL_REQUEST_TEMPLATE.md](./PULL_REQUEST_TEMPLATE.md_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in .github

| File | Link |
|------|------|
| `ISSUE_TEMPLATE.md` | [Documentation](./.github/ISSUE_TEMPLATE.md_docs.md) |
| `PULL_REQUEST_TEMPLATE.md` | [Documentation](./.github/PULL_REQUEST_TEMPLATE.md_docs.md) |

---

# Chapter 4: databento

---

## Overview

Main source code package for the databento Python library.


### Package Structure

The databento package is the main library that users import. It contains:

- **common/**: Shared utilities, types, and validation logic
- **historical/**: Historical data API client
- **live/**: Live streaming data client
- **reference/**: Reference data API client

### Architecture

The library is designed with a modular architecture where each client (historical, live, reference)
operates independently but shares common functionality through the `common` module.

### Contents

- **Documented Files**: 3
- **Subfolders**: 4

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [py.typed](./py.typed_docs.md)
- [version.py](./version.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/__init__.py_docs.md) |
| `py.typed` | [Documentation](./databento/py.typed_docs.md) |
| `version.py` | [Documentation](./databento/version.py_docs.md) |

---

# Chapter 5: examples

---

## Overview

Example scripts demonstrating how to use the databento library.


### Usage Examples

This folder contains practical examples demonstrating how to use the databento library.
Each example is a standalone Python script that can be run directly.

Examples cover:
- Historical data retrieval
- Live data streaming
- Reference data access
- Data format conversions

### Contents

- **Documented Files**: 25

### Files in This Folder

- [historical_batch_download.py](./historical_batch_download.py_docs.md)
- [historical_batch_download_async.py](./historical_batch_download_async.py_docs.md)
- [historical_batch_list_files.py](./historical_batch_list_files.py_docs.md)
- [historical_batch_list_jobs.py](./historical_batch_list_jobs.py_docs.md)
- [historical_batch_submit_job.py](./historical_batch_submit_job.py_docs.md)
- [historical_metadata.py](./historical_metadata.py_docs.md)
- [historical_metadata_get_billable_size.py](./historical_metadata_get_billable_size.py_docs.md)
- [historical_metadata_get_cost.py](./historical_metadata_get_cost.py_docs.md)
- [historical_metadata_get_dataset_condition.py](./historical_metadata_get_dataset_condition.py_docs.md)
- [historical_metadata_get_dataset_range.py](./historical_metadata_get_dataset_range.py_docs.md)
- [historical_metadata_get_record_count.py](./historical_metadata_get_record_count.py_docs.md)
- [historical_metadata_list_unit_price.py](./historical_metadata_list_unit_price.py_docs.md)
- [historical_symbology_resolve.py](./historical_symbology_resolve.py_docs.md)
- [historical_timeseries_async.py](./historical_timeseries_async.py_docs.md)
- [historical_timeseries_disk_io.py](./historical_timeseries_disk_io.py_docs.md)
- [historical_timeseries_from_file.py](./historical_timeseries_from_file.py_docs.md)
- [historical_timeseries_replay.py](./historical_timeseries_replay.py_docs.md)
- [historical_timeseries_to_df.py](./historical_timeseries_to_df.py_docs.md)
- [historical_timeseries_to_file.py](./historical_timeseries_to_file.py_docs.md)
- [historical_timeseries_to_ndarray.py](./historical_timeseries_to_ndarray.py_docs.md)

... and 5 more files

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in examples

| File | Link |
|------|------|
| `historical_batch_download.py` | [Documentation](./examples/historical_batch_download.py_docs.md) |
| `historical_batch_download_async.py` | [Documentation](./examples/historical_batch_download_async.py_docs.md) |
| `historical_batch_list_files.py` | [Documentation](./examples/historical_batch_list_files.py_docs.md) |
| `historical_batch_list_jobs.py` | [Documentation](./examples/historical_batch_list_jobs.py_docs.md) |
| `historical_batch_submit_job.py` | [Documentation](./examples/historical_batch_submit_job.py_docs.md) |
| `historical_metadata.py` | [Documentation](./examples/historical_metadata.py_docs.md) |
| `historical_metadata_get_billable_size.py` | [Documentation](./examples/historical_metadata_get_billable_size.py_docs.md) |
| `historical_metadata_get_cost.py` | [Documentation](./examples/historical_metadata_get_cost.py_docs.md) |
| `historical_metadata_get_dataset_condition.py` | [Documentation](./examples/historical_metadata_get_dataset_condition.py_docs.md) |
| `historical_metadata_get_dataset_range.py` | [Documentation](./examples/historical_metadata_get_dataset_range.py_docs.md) |
| `historical_metadata_get_record_count.py` | [Documentation](./examples/historical_metadata_get_record_count.py_docs.md) |
| `historical_metadata_list_unit_price.py` | [Documentation](./examples/historical_metadata_list_unit_price.py_docs.md) |
| `historical_symbology_resolve.py` | [Documentation](./examples/historical_symbology_resolve.py_docs.md) |
| `historical_timeseries_async.py` | [Documentation](./examples/historical_timeseries_async.py_docs.md) |
| `historical_timeseries_disk_io.py` | [Documentation](./examples/historical_timeseries_disk_io.py_docs.md) |
| `historical_timeseries_from_file.py` | [Documentation](./examples/historical_timeseries_from_file.py_docs.md) |
| `historical_timeseries_replay.py` | [Documentation](./examples/historical_timeseries_replay.py_docs.md) |
| `historical_timeseries_to_df.py` | [Documentation](./examples/historical_timeseries_to_df.py_docs.md) |
| `historical_timeseries_to_file.py` | [Documentation](./examples/historical_timeseries_to_file.py_docs.md) |
| `historical_timeseries_to_ndarray.py` | [Documentation](./examples/historical_timeseries_to_ndarray.py_docs.md) |

---

# Chapter 6: notebooks

---

## Overview

Jupyter notebooks with interactive examples and tutorials.


### Contents

- **Documented Files**: 1

### Files in This Folder

- [quickstart.ipynb](./quickstart.ipynb_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in notebooks

| File | Link |
|------|------|
| `quickstart.ipynb` | [Documentation](./notebooks/quickstart.ipynb_docs.md) |

---

# Chapter 7: scripts

---

## Overview

Utility scripts for building, testing, and linting the project.


### Contents

- **Documented Files**: 3

### Files in This Folder

- [build.sh](./build.sh_docs.md)
- [lint.sh](./lint.sh_docs.md)
- [test.sh](./test.sh_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in scripts

| File | Link |
|------|------|
| `build.sh` | [Documentation](./scripts/build.sh_docs.md) |
| `lint.sh` | [Documentation](./scripts/lint.sh_docs.md) |
| `test.sh` | [Documentation](./scripts/test.sh_docs.md) |

---

# Chapter 8: tests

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



## Files in tests

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./tests/__init__.py_docs.md) |
| `conftest.py` | [Documentation](./tests/conftest.py_docs.md) |
| `test_bento_compression.py` | [Documentation](./tests/test_bento_compression.py_docs.md) |
| `test_bento_data_source.py` | [Documentation](./tests/test_bento_data_source.py_docs.md) |
| `test_common_cram.py` | [Documentation](./tests/test_common_cram.py_docs.md) |
| `test_common_enums.py` | [Documentation](./tests/test_common_enums.py_docs.md) |
| `test_common_iterator.py` | [Documentation](./tests/test_common_iterator.py_docs.md) |
| `test_common_parsing.py` | [Documentation](./tests/test_common_parsing.py_docs.md) |
| `test_common_symbology.py` | [Documentation](./tests/test_common_symbology.py_docs.md) |
| `test_common_validation.py` | [Documentation](./tests/test_common_validation.py_docs.md) |
| `test_historical_batch.py` | [Documentation](./tests/test_historical_batch.py_docs.md) |
| `test_historical_bento.py` | [Documentation](./tests/test_historical_bento.py_docs.md) |
| `test_historical_client.py` | [Documentation](./tests/test_historical_client.py_docs.md) |
| `test_historical_data.py` | [Documentation](./tests/test_historical_data.py_docs.md) |
| `test_historical_error.py` | [Documentation](./tests/test_historical_error.py_docs.md) |
| `test_historical_metadata.py` | [Documentation](./tests/test_historical_metadata.py_docs.md) |
| `test_historical_timeseries.py` | [Documentation](./tests/test_historical_timeseries.py_docs.md) |
| `test_historical_warnings.py` | [Documentation](./tests/test_historical_warnings.py_docs.md) |
| `test_live_client.py` | [Documentation](./tests/test_live_client.py_docs.md) |
| `test_live_client_reconnect.py` | [Documentation](./tests/test_live_client_reconnect.py_docs.md) |

---

# Chapter 9: .github/workflows

---

## Overview

GitHub configuration files including workflows and templates.


### Contents

- **Documented Files**: 2

### Files in This Folder

- [release.yml](./release.yml_docs.md)
- [test.yml](./test.yml_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in .github/workflows

| File | Link |
|------|------|
| `release.yml` | [Documentation](./.github/workflows/release.yml_docs.md) |
| `test.yml` | [Documentation](./.github/workflows/test.yml_docs.md) |

---

# Chapter 10: databento/common

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 15

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [bentologging.py](./bentologging.py_docs.md)
- [constants.py](./constants.py_docs.md)
- [cram.py](./cram.py_docs.md)
- [dbnstore.py](./dbnstore.py_docs.md)
- [enums.py](./enums.py_docs.md)
- [error.py](./error.py_docs.md)
- [http.py](./http.py_docs.md)
- [iterator.py](./iterator.py_docs.md)
- [parsing.py](./parsing.py_docs.md)
- [publishers.py](./publishers.py_docs.md)
- [symbology.py](./symbology.py_docs.md)
- [system.py](./system.py_docs.md)
- [types.py](./types.py_docs.md)
- [validation.py](./validation.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/common

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/common/__init__.py_docs.md) |
| `bentologging.py` | [Documentation](./databento/common/bentologging.py_docs.md) |
| `constants.py` | [Documentation](./databento/common/constants.py_docs.md) |
| `cram.py` | [Documentation](./databento/common/cram.py_docs.md) |
| `dbnstore.py` | [Documentation](./databento/common/dbnstore.py_docs.md) |
| `enums.py` | [Documentation](./databento/common/enums.py_docs.md) |
| `error.py` | [Documentation](./databento/common/error.py_docs.md) |
| `http.py` | [Documentation](./databento/common/http.py_docs.md) |
| `iterator.py` | [Documentation](./databento/common/iterator.py_docs.md) |
| `parsing.py` | [Documentation](./databento/common/parsing.py_docs.md) |
| `publishers.py` | [Documentation](./databento/common/publishers.py_docs.md) |
| `symbology.py` | [Documentation](./databento/common/symbology.py_docs.md) |
| `system.py` | [Documentation](./databento/common/system.py_docs.md) |
| `types.py` | [Documentation](./databento/common/types.py_docs.md) |
| `validation.py` | [Documentation](./databento/common/validation.py_docs.md) |

---

# Chapter 11: databento/historical

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 2
- **Subfolders**: 1

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [client.py](./client.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/historical

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/historical/__init__.py_docs.md) |
| `client.py` | [Documentation](./databento/historical/client.py_docs.md) |

---

# Chapter 12: databento/live

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 5

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [client.py](./client.py_docs.md)
- [gateway.py](./gateway.py_docs.md)
- [protocol.py](./protocol.py_docs.md)
- [session.py](./session.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/live

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/live/__init__.py_docs.md) |
| `client.py` | [Documentation](./databento/live/client.py_docs.md) |
| `gateway.py` | [Documentation](./databento/live/gateway.py_docs.md) |
| `protocol.py` | [Documentation](./databento/live/protocol.py_docs.md) |
| `session.py` | [Documentation](./databento/live/session.py_docs.md) |

---

# Chapter 13: databento/reference

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 2
- **Subfolders**: 1

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [client.py](./client.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/reference

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/reference/__init__.py_docs.md) |
| `client.py` | [Documentation](./databento/reference/client.py_docs.md) |

---

# Chapter 14: tests/data

---

## Overview

Test files and test data for validating functionality.


### Contents

- **Documented Files**: 2
- **Subfolders**: 1

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [generator.py](./generator.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in tests/data

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./tests/data/__init__.py_docs.md) |
| `generator.py` | [Documentation](./tests/data/generator.py_docs.md) |

---

# Chapter 15: tests/mockliveserver

---

## Overview

Test files and test data for validating functionality.


### Contents

- **Documented Files**: 6

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [__main__.py](./__main__.py_docs.md)
- [controller.py](./controller.py_docs.md)
- [fixture.py](./fixture.py_docs.md)
- [server.py](./server.py_docs.md)
- [source.py](./source.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in tests/mockliveserver

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./tests/mockliveserver/__init__.py_docs.md) |
| `__main__.py` | [Documentation](./tests/mockliveserver/__main__.py_docs.md) |
| `controller.py` | [Documentation](./tests/mockliveserver/controller.py_docs.md) |
| `fixture.py` | [Documentation](./tests/mockliveserver/fixture.py_docs.md) |
| `server.py` | [Documentation](./tests/mockliveserver/server.py_docs.md) |
| `source.py` | [Documentation](./tests/mockliveserver/source.py_docs.md) |

---

# Chapter 16: databento/historical/api

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 5

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [batch.py](./batch.py_docs.md)
- [metadata.py](./metadata.py_docs.md)
- [symbology.py](./symbology.py_docs.md)
- [timeseries.py](./timeseries.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/historical/api

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/historical/api/__init__.py_docs.md) |
| `batch.py` | [Documentation](./databento/historical/api/batch.py_docs.md) |
| `metadata.py` | [Documentation](./databento/historical/api/metadata.py_docs.md) |
| `symbology.py` | [Documentation](./databento/historical/api/symbology.py_docs.md) |
| `timeseries.py` | [Documentation](./databento/historical/api/timeseries.py_docs.md) |

---

# Chapter 17: databento/reference/api

---

## Overview

Common utilities and shared functionality used across the databento library.


### Contents

- **Documented Files**: 4

### Files in This Folder

- [__init__.py](./__init__.py_docs.md)
- [adjustment.py](./adjustment.py_docs.md)
- [corporate.py](./corporate.py_docs.md)
- [security.py](./security.py_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in databento/reference/api

| File | Link |
|------|------|
| `__init__.py` | [Documentation](./databento/reference/api/__init__.py_docs.md) |
| `adjustment.py` | [Documentation](./databento/reference/api/adjustment.py_docs.md) |
| `corporate.py` | [Documentation](./databento/reference/api/corporate.py_docs.md) |
| `security.py` | [Documentation](./databento/reference/api/security.py_docs.md) |

---

# Chapter 18: tests/data/REFERENCE

---

## Overview

Test files and test data for validating functionality.


### Contents

- **Documented Files**: 4

### Files in This Folder

- [test_data.adjustment-factors.jsonl](./test_data.adjustment-factors.jsonl_docs.md)
- [test_data.corporate-actions-pit.jsonl](./test_data.corporate-actions-pit.jsonl_docs.md)
- [test_data.corporate-actions.jsonl](./test_data.corporate-actions.jsonl_docs.md)
- [test_data.security-master.jsonl](./test_data.security-master.jsonl_docs.md)

---

## Navigation

- [📑 Folder Index](./index.md)
- [🔑 Folder Keywords](./sub.md)



## Files in tests/data/REFERENCE

| File | Link |
|------|------|
| `test_data.adjustment-factors.jsonl` | [Documentation](./tests/data/REFERENCE/test_data.adjustment-factors.jsonl_docs.md) |
| `test_data.corporate-actions-pit.jsonl` | [Documentation](./tests/data/REFERENCE/test_data.corporate-actions-pit.jsonl_docs.md) |
| `test_data.corporate-actions.jsonl` | [Documentation](./tests/data/REFERENCE/test_data.corporate-actions.jsonl_docs.md) |
| `test_data.security-master.jsonl` | [Documentation](./tests/data/REFERENCE/test_data.security-master.jsonl_docs.md) |

---

# Conclusion

This comprehensive book has documented the entire databento-python repository. For more details, refer to individual file documentation or use the global keyword index.

**Total Folders Documented**: 16
**Documentation Date**: 2025-11-15

