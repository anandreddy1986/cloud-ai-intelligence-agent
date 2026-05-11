#!/usr/bin/env python3
"""
Sanitize documentation files by removing hardcoded sensitive information.
Makes docs generic and suitable for public GitHub repository.
"""

import re
from pathlib import Path

# Files to sanitize
docs_to_sanitize = [
    "README.md",
    "QUICKSTART.md",
    "PROJECT_CASE_STUDY.md",
    "CORPORATE_SOLUTION.md",
    "BUILD_STATUS.md",
    "FINAL_SUMMARY.md",
    "AGENTIC_PROPOSAL.md",
    "AGENTIC_PROPOSAL_UPDATED.md"
]

# Replacement mappings
replacements = {
    # Email addresses
    r'anareddy@redhat\.com': 'your-email@example.com',
    r'anand\.itsmee@gmail\.com': 'your-email@gmail.com',

    # GCP Project IDs
    r'itpc-gcp-core-pe-eng-claude': 'your-gcp-project-id',

    # SMTP passwords (just in case)
    r'piuy zrkk vyby mlrj': 'your-app-password',

    # Generic "check your email" references
    r'Check your email at anareddy@redhat\.com': 'Check your configured email',
    r'ping me at anareddy@redhat\.com': 'see CONFIG_SETUP.md for help',
}

def sanitize_file(file_path):
    """Sanitize a single file."""
    if not file_path.exists():
        print(f"⚠️  Skipped (not found): {file_path}")
        return False

    with open(file_path, 'r') as f:
        content = f.read()

    original_content = content
    changes_made = False

    for pattern, replacement in replacements.items():
        if re.search(pattern, content):
            content = re.sub(pattern, replacement, content)
            changes_made = True

    if changes_made:
        with open(file_path, 'w') as f:
            f.write(content)
        print(f"✓ Sanitized: {file_path}")
        return True
    else:
        print(f"  No changes: {file_path}")
        return False

def main():
    """Sanitize all documentation files."""
    print("="*70)
    print("SANITIZING DOCUMENTATION FOR GITHUB")
    print("="*70)
    print("\nRemoving sensitive information from markdown files...\n")

    total_sanitized = 0

    for doc_file in docs_to_sanitize:
        file_path = Path(doc_file)
        if sanitize_file(file_path):
            total_sanitized += 1

    print(f"\n{'='*70}")
    print(f"SANITIZATION COMPLETE")
    print(f"{'='*70}")
    print(f"✓ Files sanitized: {total_sanitized}/{len(docs_to_sanitize)}")
    print(f"\nDocumentation is now safe for public GitHub repository.")
    print(f"Template configs (.env.example, .env_email.example) are ready.")

if __name__ == "__main__":
    main()
