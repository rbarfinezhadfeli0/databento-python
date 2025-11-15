# Documentation: tests/data/REFERENCE/test_data.adjustment-factors.jsonl
**File Path:** `tests/data/REFERENCE/test_data.adjustment-factors.jsonl`
**File Size:** 1250 bytes
**Lines of Code:** 2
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
- **Filename:** `test_data.adjustment-factors.jsonl`
- **Extension:** `.jsonl`
- **Directory:** `tests/data/REFERENCE`
- **Relative Path:** `tests/data/REFERENCE/test_data.adjustment-factors.jsonl`

---
## Original Source Code
```jsonl
{"security_id":39827,"event_id":197496,"event_type":"DIV","issuer_name":"Microsoft Corporation","security_type":"EQS","primary_exchange":"USNASD","operating_mic":"XNAS","nasdaq_symbol":"MSFT","local_code":"MSFT","local_code_resulting":null,"isin":"US5949181045","isin_resulting":null,"us_code":"594918104","status":"A","ex_date":"2007-02-13","factor":0.996544574982723,"close":28.94,"currency":"USD","sentiment":1.00362819626814,"reason":17,"detail":"QTR Dividend (cash) of USD0.100000000/EQS [DIVPAYRATE=0.100000000] [DIVCURRENCY=USD] [DIVPERIOD=QTR] [OPTION=1] [EXCHGCD=USNASD]","ts_created":"2024-06-10T07:21:25.845228Z"}
{"security_id":39827,"event_id":197496,"event_type":"DIV","issuer_name":"Microsoft Corporation","security_type":"EQS","primary_exchange":"USNASD","operating_mic":"XNAS","nasdaq_symbol":"MSFT","local_code":"MSFT","local_code_resulting":null,"isin":"US5949181045","isin_resulting":null,"us_code":"594918104","status":"A","ex_date":"2007-02-13","factor":0.996544574982723,"close":28.94,"currency":"USD","sentiment":1.00362819626814,"reason":17,"detail":"QTR Dividend (cash) of USD0.100000000/EQS [DIVPAYRATE=0.100000000] [DIVCURRENCY=USD] [DIVPERIOD=QTR] [OPTION=1] [EXCHGCD=USNASD]","ts_created":"2024-06-10T07:21:25.845228Z"}

```

---
## High-Level Overview
### Purpose

This is a **JSON data file** containing structured data. ### Content Summary

- **Total Lines:** 2
- **Total Characters:** 1250
- **Total Words:** 144

**Preview (first 10 lines):**
```
{"security_id":39827,"event_id":197496,"event_type":"DIV","issuer_name":"Microsoft Corporation","security_type":"EQS","primary_exchange":"USNASD","operating_mic":"XNAS","nasdaq_symbol":"MSFT","local_code":"MSFT","local_code_resulting":null,"isin":"US5949181045","isin_resulting":null,"us_code":"594918104","status":"A","ex_date":"2007-02-13","factor":0.996544574982723,"close":28.94,"currency":"USD","sentiment":1.00362819626814,"reason":17,"detail":"QTR Dividend (cash) of USD0.100000000/EQS [DIVPAYRATE=0.100000000] [DIVCURRENCY=USD] [DIVPERIOD=QTR] [OPTION=1] [EXCHGCD=USNASD]","ts_created":"2024-06-10T07:21:25.845228Z"}
{"security_id":39827,"event_id":197496,"event_type":"DIV","issuer_name":"Microsoft Corporation","security_type":"EQS","primary_exchange":"USNASD","operating_mic":"XNAS","nasdaq_symbol":"MSFT","local_code":"MSFT","local_code_resulting":null,"isin":"US5949181045","isin_resulting":null,"us_code":"594918104","status":"A","ex_date":"2007-02-13","factor":0.996544574982723,"close":28.94,"currency":"USD","sentiment":1.00362819626814,"reason":17,"detail":"QTR Dividend (cash) of USD0.100000000/EQS [DIVPAYRATE=0.100000000] [DIVCURRENCY=USD] [DIVPERIOD=QTR] [OPTION=1] [EXCHGCD=USNASD]","ts_created":"2024-06-10T07:21:25.845228Z"}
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

- [databento/**/data.adjustment-factors.jsonl.py](../../databento/**/data.adjustment-factors.jsonl.py)

### Folder Context

This file is part of the `tests/data/REFERENCE` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. ### Running Tests

```bash
# Run this specific test file
pytest tests/data/REFERENCE/test_data.adjustment-factors.jsonl

# Run with verbose output
pytest tests/data/REFERENCE/test_data.adjustment-factors.jsonl -v

# Run with coverage
pytest tests/data/REFERENCE/test_data.adjustment-factors.jsonl --cov
```


---
