# Keywords: databento/common/validation.py

**Total Keywords Extracted:** 34
**Source File:** [databento/common/validation.py](./validation.py_docs.md)

---

## Functions

### `decorator`

**Type:** function

**Context:** Function: decorator

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `deprecated`

**Type:** function

**Context:** Decorate for a function that will emit a deprecation warning.

    Parameters
    ----------
    name : str, optional
        An optional name to use instead of the actual function name.

    Returns


**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_enum`

**Type:** function

**Context:** Validate whether the given value is either the correct Enum type, or a
    valid value of that enum.

    Parameters
    ----------
    value : Enum or str, optional
        The value to validate.
   

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_file_write_path`

**Type:** function

**Context:** Validate whether the given value is a valid path to a writable file.

    Parameters
    ----------
    value: PathLike[str] or str
        The value to validate.
    param : str
        The name of t

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_gateway`

**Type:** function

**Context:** Validate that the given value is a valid gateway URL.

    Parameters
    ----------
    url : str
        The URL to validate

    Returns
    -------
    str
        The gateway URL if it is valid.


**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_path`

**Type:** function

**Context:** Validate whether the given value is a valid path.

    Parameters
    ----------
    value: PathLike[str] or str
        The value to validate.
    param : str
        The name of the parameter being 

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_semantic_string`

**Type:** function

**Context:** Validate whether a string contains a semantic value.

    A string is considered absent of meaning if:
        - It is empty.
        - It contains only whitespace.
        - It contains unprintable c

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `validate_smart_symbol`

**Type:** function

**Context:** Validate whether symbol has a valid smart symbol format.

    Parameters
    ----------
    symbol: str
        The smart symbol to validate.

    Raises
    ------
    ValueError
        If symbol is

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `wrapper`

**Type:** function

**Context:** Function: wrapper

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

## Constants

### `E`

**Type:** constant

**Context:** Constant = TypeVar("E", bound=Enum)

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `_D`

**Type:** constant

**Context:** Constant = TypeVar("_D", bound=Callable)  # type: ignore [type-arg]

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

## Imports

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `Callable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `DBNError`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `Enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `Path`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `PathLike`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `TypeVar`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `functools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `os`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `parse`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `pathlib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `urllib`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `urlsplit`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `urlunsplit`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

### `warnings`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/validation.py](./validation.py_docs.md)

---

