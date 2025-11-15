# Documentation: tests/data/REFERENCE/test_data.security-master.jsonl
**File Path:** `tests/data/REFERENCE/test_data.security-master.jsonl`
**File Size:** 2426 bytes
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
- **Filename:** `test_data.security-master.jsonl`
- **Extension:** `.jsonl`
- **Directory:** `tests/data/REFERENCE`
- **Relative Path:** `tests/data/REFERENCE/test_data.security-master.jsonl`

---
## Original Source Code
```jsonl
{"ts_record":"2024-08-07T23:00:00Z","ts_effective":"2024-08-07T00:00:00Z","listing_id":"L-135825","listing_group_id":"LG-7964616","security_id":"S-33449","issuer_id":"I-30017","listing_status":"L","listing_source":"M","listing_created_date":"2001-05-05","listing_date":"1980-12-12","delisting_date":null,"issuer_name":"Apple Inc","security_type":"EQS","security_description":"Ordinary Shares","primary_exchange":"USNASD","exchange":"USNASD","operating_mic":"XNAS","symbol":"AAPL_KZ","nasdaq_symbol":"AAPL_KZ","local_code":"AAPL","isin":"US0378331005","us_code":"037833100","bbg_comp_id":"BBG000B9XRY4","bbg_comp_ticker":"AAPL US","figi":"BBG000B9Y5X2","figi_ticker":"AAPL UW","fisn":null,"lei":"HWUPKR0MPOU8FGXBT394","sic":"3571","cik":"0000320193","gics":null,"naics":"334111","cic":"US31","cfi":"ESVUFR","incorporation_country":"US","listing_country":"US","register_country":"US","trading_currency":"USD","multi_currency":false,"segment_mic_name":"Global Select","segment_mic":"XNGS","structure":null,"lot_size":100,"par_value":0.00001,"par_value_currency":"USD","voting":"V","vote_per_sec":1.0,"shares_outstanding":15204137000,"shares_outstanding_date":"2024-07-19","ts_created":"2024-08-21T03:49:45.938634Z"}
{"ts_record":"2024-08-07T23:00:00Z","ts_effective":"2024-08-15T00:00:00Z","listing_id":"L-135825","listing_group_id":"LG-7964616","security_id":"S-33449","issuer_id":"I-30017","listing_status":"L","listing_source":"M","listing_created_date":"2001-05-05","listing_date":"1980-12-12","delisting_date":null,"issuer_name":"Apple Inc","security_type":"EQS","security_description":"Ordinary Shares","primary_exchange":"USNASD","exchange":"USNASD","operating_mic":"XNAS","symbol":"AAPL_KZ","nasdaq_symbol":"AAPL_KZ","local_code":"AAPL","isin":"US0378331005","us_code":"037833100","bbg_comp_id":"BBG000B9XRY4","bbg_comp_ticker":"AAPL US","figi":"BBG000B9Y5X2","figi_ticker":"AAPL UW","fisn":null,"lei":"HWUPKR0MPOU8FGXBT394","sic":"3571","cik":"0000320193","gics":null,"naics":"334111","cic":"US31","cfi":"ESVUFR","incorporation_country":"US","listing_country":"US","register_country":"US","trading_currency":"USD","multi_currency":false,"segment_mic_name":"Global Select","segment_mic":"XNGS","structure":null,"lot_size":100,"par_value":0.00001,"par_value_currency":"USD","voting":"V","vote_per_sec":1.0,"shares_outstanding":15204137000,"shares_outstanding_date":"2024-07-19","ts_created":"2024-08-21T03:49:45.952760Z"}

```

---
## High-Level Overview
### Purpose

This is a **JSON data file** containing structured data. ### Content Summary

- **Total Lines:** 2
- **Total Characters:** 2426
- **Total Words:** 260

**Preview (first 10 lines):**
```
{"ts_record":"2024-08-07T23:00:00Z","ts_effective":"2024-08-07T00:00:00Z","listing_id":"L-135825","listing_group_id":"LG-7964616","security_id":"S-33449","issuer_id":"I-30017","listing_status":"L","listing_source":"M","listing_created_date":"2001-05-05","listing_date":"1980-12-12","delisting_date":null,"issuer_name":"Apple Inc","security_type":"EQS","security_description":"Ordinary Shares","primary_exchange":"USNASD","exchange":"USNASD","operating_mic":"XNAS","symbol":"AAPL_KZ","nasdaq_symbol":"AAPL_KZ","local_code":"AAPL","isin":"US0378331005","us_code":"037833100","bbg_comp_id":"BBG000B9XRY4","bbg_comp_ticker":"AAPL US","figi":"BBG000B9Y5X2","figi_ticker":"AAPL UW","fisn":null,"lei":"HWUPKR0MPOU8FGXBT394","sic":"3571","cik":"0000320193","gics":null,"naics":"334111","cic":"US31","cfi":"ESVUFR","incorporation_country":"US","listing_country":"US","register_country":"US","trading_currency":"USD","multi_currency":false,"segment_mic_name":"Global Select","segment_mic":"XNGS","structure":null,"lot_size":100,"par_value":0.00001,"par_value_currency":"USD","voting":"V","vote_per_sec":1.0,"shares_outstanding":15204137000,"shares_outstanding_date":"2024-07-19","ts_created":"2024-08-21T03:49:45.938634Z"}
{"ts_record":"2024-08-07T23:00:00Z","ts_effective":"2024-08-15T00:00:00Z","listing_id":"L-135825","listing_group_id":"LG-7964616","security_id":"S-33449","issuer_id":"I-30017","listing_status":"L","listing_source":"M","listing_created_date":"2001-05-05","listing_date":"1980-12-12","delisting_date":null,"issuer_name":"Apple Inc","security_type":"EQS","security_description":"Ordinary Shares","primary_exchange":"USNASD","exchange":"USNASD","operating_mic":"XNAS","symbol":"AAPL_KZ","nasdaq_symbol":"AAPL_KZ","local_code":"AAPL","isin":"US0378331005","us_code":"037833100","bbg_comp_id":"BBG000B9XRY4","bbg_comp_ticker":"AAPL US","figi":"BBG000B9Y5X2","figi_ticker":"AAPL UW","fisn":null,"lei":"HWUPKR0MPOU8FGXBT394","sic":"3571","cik":"0000320193","gics":null,"naics":"334111","cic":"US31","cfi":"ESVUFR","incorporation_country":"US","listing_country":"US","register_country":"US","trading_currency":"USD","multi_currency":false,"segment_mic_name":"Global Select","segment_mic":"XNGS","structure":null,"lot_size":100,"par_value":0.00001,"par_value_currency":"USD","voting":"V","vote_per_sec":1.0,"shares_outstanding":15204137000,"shares_outstanding_date":"2024-07-19","ts_created":"2024-08-21T03:49:45.952760Z"}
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

- [databento/**/data.security-master.jsonl.py](../../databento/**/data.security-master.jsonl.py)

### Folder Context

This file is part of the `tests/data/REFERENCE` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. ### Running Tests

```bash
# Run this specific test file
pytest tests/data/REFERENCE/test_data.security-master.jsonl

# Run with verbose output
pytest tests/data/REFERENCE/test_data.security-master.jsonl -v

# Run with coverage
pytest tests/data/REFERENCE/test_data.security-master.jsonl --cov
```


---
