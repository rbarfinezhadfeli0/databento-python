# Keywords: tests/test_release.py

**Total Keywords Extracted:** 15
**Source File:** [tests/test_release.py](./test_release.py_docs.md)

---

## Functions

### `fixture_changelog`

**Type:** function

**Context:** Fixture for the text of CHANGELOG.md.

    Returns
    -------
    str

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `fixture_pyproject_version`

**Type:** function

**Context:** Fixture for the version text of project.toml.

    Returns
    -------
    str

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `test_release_changelog`

**Type:** function

**Context:** Test that CHANGELOG.md and pyproject.toml contain correct version
    information.

    This test verifies that:
        - The version in `version.py` matches the latest release note
        - The ver

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

## Constants

### `CHANGELOG_RELEASE_TITLE`

**Type:** constant

**Context:** Constant = re.compile(r"## (?P<version>\d+\.\d+\.\d+) - (?P<date>.+)\n")

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

## Imports

### `PROJECT_ROOT`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `date`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `operator`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `pytest`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `re`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `tests`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

### `tomli`

**Type:** import

**Context:** Imported from stdlib

**Documentation:** See [tests/test_release.py](./test_release.py_docs.md)

---

