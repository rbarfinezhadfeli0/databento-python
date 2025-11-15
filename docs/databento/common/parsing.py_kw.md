# Keywords: databento/common/parsing.py

**Total Keywords Extracted:** 43
**Source File:** [databento/common/parsing.py](./parsing.py_docs.md)

---

## Functions

### `convert_date_columns`

**Type:** function

**Context:** Convert the specified columns in a DataFrame to date objects.

    The function modifies the input DataFrame in place.

    Parameters
    ----------
    df : pandas.DataFrame
        The pandas DataF

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `convert_datetime_columns`

**Type:** function

**Context:** Convert the specified columns in a DataFrame to pandas Timestamp objects.

    Parameters
    ----------
    df : pandas.DataFrame
        The pandas DataFrame to modify.
    columns : List[str]
     

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `datetime_to_date_string`

**Type:** function

**Context:** Return a valid date string from the given value.

    Parameters
    ----------
    value : pd.Timestamp, date, str, or int
        The value to parse.

    Returns
    -------
    str

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `datetime_to_string`

**Type:** function

**Context:** Return a valid datetime string from the given value.

    Parameters
    ----------
    value : pd.Timestamp, datetime, date, str, or int
        The value to parse.

    Returns
    -------
    str

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `datetime_to_unix_nanoseconds`

**Type:** function

**Context:** Return a valid UNIX nanosecond timestamp from the given value.

    Parameters
    ----------
    value : pd.Timestamp, date, str, or int
        The value to parse.

    Returns
    -------
    int

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `optional_symbols_list_to_list`

**Type:** function

**Context:** Create a list from an optional symbols string or iterable of symbol
    strings. If symbols is `None`, this function returns `[ALL_SYMBOLS]`.

    Parameters
    ----------
    symbols : Iterable of s

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `symbols_list_to_list`

**Type:** function

**Context:** Create a list from a symbols string or iterable of symbol strings.

    Parameters
    ----------
    symbols : Iterable of str or int or Number, or str or int or Number
        The symbols to concate

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `values_list_to_string`

**Type:** function

**Context:** Concatenate a values string or iterable of string values.

    Parameters
    ----------
    values : iterable of str or str
        The values to concatenate.

    Returns
    -------
    str

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

## Imports

### `ALL_SYMBOLS`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `Any`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `BytesIO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `IO`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `Integral`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `Iterable`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `SType`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `TextIOWrapper`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `abc`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `as`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `collections`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `constants`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `databento_dbn`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `date`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `datetime`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `def`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `functools`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `io`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `numbers`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `pandas`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `partial`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `pd`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `singledispatch`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `typing`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `validate_smart_symbol`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `validation`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `zstandard`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

## Type Hints

### `DataFrame`

**Type:** type_hint

**Context:** Type annotation: pd.DataFrame

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `Number`

**Type:** type_hint

**Context:** Type annotation: Iterable of str or int or Number

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

### `Timestamp`

**Type:** type_hint

**Context:** Type annotation: pd.Timestamp

**Documentation:** See [databento/common/parsing.py](./parsing.py_docs.md)

---

