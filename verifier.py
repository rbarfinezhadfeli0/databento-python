#!/usr/bin/env python3
"""
Documentation Verifier
Validates links, creates checksums, and generates verification report.
"""

import os
import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Tuple
import re

class DocVerifier:
    def __init__(self, repo_root: str, docs_dir: str = "docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.errors = []
        self.warnings = []
        self.stats = {
            'files_verified': 0,
            'links_checked': 0,
            'broken_links': 0,
            'checksums_created': 0
        }

    def calculate_checksum(self, file_path: Path) -> str:
        """Calculate SHA256 checksum of a file."""
        sha256 = hashlib.sha256()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(8192), b''):
                sha256.update(chunk)
        return sha256.hexdigest()

    def create_checksums(self) -> Dict[str, str]:
        """Create checksums for all generated markdown files."""
        print("Generating checksums...")
        checksums = {}

        for md_file in self.docs_dir.rglob('*.md'):
            rel_path = str(md_file.relative_to(self.docs_dir))
            checksum = self.calculate_checksum(md_file)
            checksums[rel_path] = checksum
            self.stats['checksums_created'] += 1

        print(f"✓ Created {len(checksums)} checksums")
        return checksums

    def extract_links(self, content: str) -> List[str]:
        """Extract markdown links from content."""
        # Match [text](link) and [text](link "title")
        links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        return [link[1].split()[0] for link in links]  # Remove optional titles

    def validate_link(self, link: str, source_file: Path) -> bool:
        """Validate if a link target exists."""
        # Skip external links
        if link.startswith('http://') or link.startswith('https://'):
            return True

        # Skip anchors only
        if link.startswith('#'):
            return True

        # Remove anchor from link
        link = link.split('#')[0]
        if not link:
            return True

        # Resolve relative link
        target = (source_file.parent / link).resolve()

        # Check if target exists
        return target.exists()

    def verify_links(self) -> Tuple[List, List]:
        """Verify all links in markdown files."""
        print("Verifying links...")
        broken_links = []
        all_links = []

        for md_file in self.docs_dir.rglob('*.md'):
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                links = self.extract_links(content)
                self.stats['links_checked'] += len(links)

                for link in links:
                    all_links.append((str(md_file.relative_to(self.docs_dir)), link))

                    if not self.validate_link(link, md_file):
                        broken_links.append({
                            'file': str(md_file.relative_to(self.docs_dir)),
                            'link': link
                        })
                        self.stats['broken_links'] += 1

                self.stats['files_verified'] += 1

            except Exception as e:
                self.warnings.append(f"Could not verify links in {md_file}: {e}")

        if broken_links:
            print(f"⚠ Found {len(broken_links)} broken links")
        else:
            print(f"✓ All {self.stats['links_checked']} links verified")

        return broken_links, all_links

    def get_file_stats(self) -> Dict:
        """Get statistics about generated files."""
        stats = {
            'total_files': 0,
            'total_size': 0,
            'by_type': {},
            'by_folder': {}
        }

        for file in self.docs_dir.rglob('*'):
            if file.is_file():
                stats['total_files'] += 1
                stats['total_size'] += file.stat().st_size

                # By type
                ext = file.suffix or 'no_ext'
                stats['by_type'][ext] = stats['by_type'].get(ext, 0) + 1

                # By folder
                folder = str(file.parent.relative_to(self.docs_dir))
                stats['by_folder'][folder] = stats['by_folder'].get(folder, 0) + 1

        return stats

    def load_manifest(self) -> Dict:
        """Load manifest.json."""
        manifest_path = self.docs_dir / 'manifest.json'
        if manifest_path.exists():
            with open(manifest_path, 'r') as f:
                return json.load(f)
        return {}

    def generate_report(self, broken_links: List, file_stats: Dict, checksums: Dict) -> str:
        """Generate verification_report.md."""
        print("Generating verification report...")
        doc = []

        doc.append("# Documentation Verification Report\n\n")
        doc.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        doc.append(f"**Repository**: databento-python\n\n")
        doc.append("---\n\n")

        # Summary
        doc.append("## Summary\n\n")
        doc.append(f"- **Total Files Generated**: {file_stats['total_files']}\n")
        doc.append(f"- **Total Size**: {file_stats['total_size'] / 1024 / 1024:.2f} MB\n")
        doc.append(f"- **Files Verified**: {self.stats['files_verified']}\n")
        doc.append(f"- **Links Checked**: {self.stats['links_checked']}\n")
        doc.append(f"- **Broken Links**: {self.stats['broken_links']}\n")
        doc.append(f"- **Checksums Created**: {self.stats['checksums_created']}\n")
        doc.append("\n---\n\n")

        # Status
        doc.append("## Verification Status\n\n")
        if self.stats['broken_links'] == 0 and not self.errors:
            doc.append("✅ **PASSED** - All checks passed successfully!\n\n")
        elif self.stats['broken_links'] > 0:
            doc.append(f"⚠️ **WARNING** - Found {self.stats['broken_links']} broken links\n\n")
        else:
            doc.append(f"❌ **FAILED** - {len(self.errors)} errors found\n\n")

        doc.append("---\n\n")

        # File Statistics
        doc.append("## File Statistics\n\n")
        doc.append("### By Type\n\n")
        doc.append("| Type | Count |\n")
        doc.append("|------|-------|\n")
        for ext, count in sorted(file_stats['by_type'].items(), key=lambda x: -x[1]):
            doc.append(f"| {ext} | {count} |\n")
        doc.append("\n")

        doc.append("### By Folder\n\n")
        doc.append("| Folder | Files |\n")
        doc.append("|--------|-------|\n")
        for folder, count in sorted(file_stats['by_folder'].items(), key=lambda x: -x[1])[:20]:
            folder_display = folder if folder != '.' else 'root'
            doc.append(f"| {folder_display} | {count} |\n")
        doc.append("\n---\n\n")

        # Broken Links
        if broken_links:
            doc.append("## Broken Links\n\n")
            doc.append(f"Found {len(broken_links)} broken link(s):\n\n")

            # Group by file
            by_file = {}
            for item in broken_links:
                file = item['file']
                if file not in by_file:
                    by_file[file] = []
                by_file[file].append(item['link'])

            for file, links in sorted(by_file.items()):
                doc.append(f"### {file}\n\n")
                for link in links:
                    doc.append(f"- `{link}`\n")
                doc.append("\n")

            doc.append("---\n\n")

        # Warnings
        if self.warnings:
            doc.append("## Warnings\n\n")
            for warning in self.warnings:
                doc.append(f"- {warning}\n")
            doc.append("\n---\n\n")

        # Errors
        if self.errors:
            doc.append("## Errors\n\n")
            for error in self.errors:
                doc.append(f"- {error}\n")
            doc.append("\n---\n\n")

        # Binary Files Report
        manifest = self.load_manifest()
        if manifest.get('file_map', {}).get('binary'):
            doc.append("## Binary Files\n\n")
            doc.append(f"The following {len(manifest['file_map']['binary'])} binary files were detected and not documented:\n\n")
            for binary_file in sorted(manifest['file_map']['binary'])[:20]:
                size = (self.repo_root / binary_file).stat().st_size if (self.repo_root / binary_file).exists() else 0
                doc.append(f"- `{binary_file}` ({size / 1024:.1f} KB)\n")
            if len(manifest['file_map']['binary']) > 20:
                doc.append(f"\n... and {len(manifest['file_map']['binary']) - 20} more binary files\n")
            doc.append("\n---\n\n")

        # Checksums Sample
        doc.append("## Checksums (Sample)\n\n")
        doc.append("SHA256 checksums for documentation files (first 10):\n\n")
        doc.append("| File | Checksum |\n")
        doc.append("|------|----------|\n")
        for file, checksum in sorted(checksums.items())[:10]:
            doc.append(f"| {file} | `{checksum[:16]}...` |\n")
        doc.append(f"\nTotal: {len(checksums)} files checksummed\n")
        doc.append("\n---\n\n")

        # Best Practices Check
        doc.append("## Best Practices Validation\n\n")
        doc.append("### Required Files\n\n")
        required_files = [
            'index.md',
            'keywords.md',
            'comprehensive_book.md',
            'manifest.json',
            'README.md'
        ]

        doc.append("| File | Status |\n")
        doc.append("|------|--------|\n")
        for req_file in required_files:
            exists = (self.docs_dir / req_file).exists()
            status = "✅ Exists" if exists else "❌ Missing"
            doc.append(f"| {req_file} | {status} |\n")
        doc.append("\n---\n\n")

        # Conclusion
        doc.append("## Conclusion\n\n")
        if self.stats['broken_links'] == 0 and not self.errors:
            doc.append("Documentation generation completed successfully with no issues.\n\n")
        else:
            doc.append("Documentation generation completed with some warnings or errors. ")
            doc.append("Review the sections above for details.\n\n")

        doc.append(f"**Report Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

        return "".join(doc)

    def update_manifest(self, checksums: Dict) -> None:
        """Update manifest.json with final statistics and checksums."""
        print("Updating manifest...")
        manifest_path = self.docs_dir / 'manifest.json'

        manifest = {}
        if manifest_path.exists():
            with open(manifest_path, 'r') as f:
                manifest = json.load(f)

        # Update stats
        file_stats = self.get_file_stats()
        manifest['docs_created'] = file_stats['total_files']
        manifest['bytes_written'] = file_stats['total_size']
        manifest['checksums'] = checksums
        manifest['timestamp_end'] = datetime.now().isoformat()
        manifest['verification'] = {
            'files_verified': self.stats['files_verified'],
            'links_checked': self.stats['links_checked'],
            'broken_links': self.stats['broken_links'],
            'status': 'passed' if self.stats['broken_links'] == 0 else 'warnings'
        }

        with open(manifest_path, 'w') as f:
            json.dump(manifest, f, indent=2)

        print("✓ Updated manifest.json")

def main():
    verifier = DocVerifier("/home/user/databento-python")

    print(f"\n{'='*70}")
    print("Documentation Verification")
    print(f"{'='*70}\n")

    # Create checksums
    checksums = verifier.create_checksums()

    # Verify links
    broken_links, all_links = verifier.verify_links()

    # Get file stats
    file_stats = verifier.get_file_stats()

    # Generate report
    report = verifier.generate_report(broken_links, file_stats, checksums)
    with open(verifier.docs_dir / 'verification_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
    print("✓ Created verification_report.md")

    # Update manifest
    verifier.update_manifest(checksums)

    print(f"\n{'='*70}")
    print("Verification Complete!")
    print(f"{'='*70}")
    print(f"Files Verified: {verifier.stats['files_verified']}")
    print(f"Links Checked: {verifier.stats['links_checked']}")
    print(f"Broken Links: {verifier.stats['broken_links']}")
    print(f"Status: {'✅ PASSED' if verifier.stats['broken_links'] == 0 else '⚠️ WARNINGS'}")
    print(f"{'='*70}\n")

    return {
        'status': 'passed' if verifier.stats['broken_links'] == 0 else 'warnings',
        'broken_links': verifier.stats['broken_links']
    }

if __name__ == "__main__":
    result = main()
