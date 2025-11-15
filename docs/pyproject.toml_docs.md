# Documentation: pyproject.toml
**File Path:** `pyproject.toml`
**File Size:** 2077 bytes
**Lines of Code:** 80
**Last Analyzed:** 2025-11-15 12:53:42

---
## Table of Contents
1. [File Metadata](#file-metadata)
2. [Original Source Code](#original-source-code)
3. [High-Level Overview](#high-level-overview)
4. [Detailed Walkthrough](#detailed-walkthrough)
5. [Usage Examples](#usage-examples)
6. [Performance & Security Notes](#performance--security-notes)
7. [Related Files](#related-files)
8. [Testing](#testing)

---
## File Metadata
- **Filename:** `pyproject.toml`
- **Extension:** `.toml`
- **Directory:** `.`
- **Relative Path:** `pyproject.toml`

---
## Original Source Code
```toml
[tool.poetry]
name = "databento"
version = "0.50.0"
description = "Official Python client library for Databento"
authors = [
    "Databento <support@databento.com>",
]
license = "Apache License 2.0"
packages = [
    {include = "databento"},
    {include = "databento/py.typed"},
]
classifiers = [
    "Development Status :: 4 - Beta",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Office/Business :: Financial",
    "Topic :: Office/Business :: Financial :: Investment",
]
readme = "README.md"
documentation = "https://databento.com/docs"
homepage = "https://databento.com"
repository = "https://github.com/databento/databento-python"

[tool.poetry.urls]
"Bug Tracker" = "https://github.com/databento/databento-python/issues"

[tool.poetry.dependencies]
python = "^3.9"
aiohttp = [
    {version = "^3.8.3", python = "<3.12"},
    {version = "^3.9.0", python = "^3.12"}
]
databento-dbn = "0.29.0"
numpy = [
    {version = ">=1.23.5", python = "<3.12"},
    {version = ">=1.26.0", python = "^3.12"}
]
pandas = ">=1.5.3"
pip-system-certs = {version=">=4.0", markers="platform_system == 'Windows'"}
pyarrow = ">=13.0.0"
requests = ">=2.25.1"
zstandard = ">=0.21.0"

[tool.poetry.group.dev.dependencies]
black = "^23.9.1"
mypy = "1.5.1"
pytest = "^7.4.2"
pytest-asyncio = "==0.21.1"
ruff = "^0.0.291"
types-requests = "^2.30.0.0"
tomli = "^2.0.1"
teamcity-messages = "^1.32"
types-pytz = "^2024.1.0.20240203"
types-aiofiles = "^23.2.0.20240403"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.black]
line_length = 100

[tool.mypy]
python_version = 3.9
disallow_untyped_defs = true
disallow_any_generics = true
disallow_subclassing_any = true
ignore_missing_imports = true
namespace_packages = true
no_strict_optional = true
warn_no_return = true
warn_unused_configs = true
warn_unused_ignores = true
plugins = ["numpy.typing.mypy_plugin"]

[tool.pytest.ini_options]
testpaths = ["tests"]
asyncio_mode = "auto"

```

---
## High-Level Overview
### Purpose

This is a **TOML configuration file**. It defines the Python project configuration, dependencies, and build settings.

### Content Summary

- **Total Lines:** 80
- **Total Characters:** 2077
- **Total Words:** 258

**Preview (first 10 lines):**
```
[tool.poetry]
name = "databento"
version = "0.50.0"
description = "Official Python client library for Databento"
authors = [
    "Databento <support@databento.com>",
]
license = "Apache License 2.0"
packages = [
    {include = "databento"},
... (70 more lines)
```


---
## Detailed Walkthrough
This file contains textual content. See the Original Source Code section above for the complete content.


---
## Usage Examples
No specific usage examples available for this file type.


---
## Performance & Security Notes
No significant security or performance concerns detected.


---
## Related Files
### Directly Related Files

- [CHANGELOG.md](../../CHANGELOG.md)
- [README.md](../../README.md)
- [tests/**/test_pyproject.py](../../tests/**/test_pyproject.py)

### Folder Context

This file is part of the `.` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_pyproject.py`
- `tests/**/test_*pyproject*.py`

Run all tests:
```bash
pytest
```


---
