#!/usr/bin/env python3
"""
Generate final summary JSON
"""

import json
from pathlib import Path

def main():
    docs_dir = Path("/home/user/databento-python/docs")

    # Load manifest
    with open(docs_dir / "manifest.json", 'r') as f:
        manifest = json.load(f)

    # Count words
    total_words = 0
    for md_file in docs_dir.rglob('*.md'):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
            total_words += len(content.split())

    summary = {
        "repo_source": manifest.get("repo_source"),
        "repo_fingerprint": manifest.get("repo_fingerprint"),
        "files_scanned": manifest.get("files_scanned"),
        "docs_created": manifest.get("docs_created"),
        "words_estimated": total_words,
        "bytes_written": manifest.get("bytes_written"),
        "errors": []
    }

    print(json.dumps(summary, indent=2))
    return summary

if __name__ == "__main__":
    main()
