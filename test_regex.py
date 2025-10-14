#!/usr/bin/env python3
"""
Test regex pattern
"""

import re

test_line = "2. **Procedure:**"
patterns = [
    r"^\s*(?:##?\s*)?\d+\.\s*\*\*Procedure\*\*:?\s*$",
    r"^\s*\d+\.\s*\*\*Procedure\*\*:?",
    r"^\d+\.\s*\*\*Procedure\*\*",
    r"\*\*Procedure\*\*"
]

print(f"Testing line: '{test_line}'")
for i, pattern in enumerate(patterns):
    match = re.match(pattern, test_line, re.I)
    print(f"Pattern {i+1}: {pattern} -> {'MATCH' if match else 'NO MATCH'}")
    if match:
        print(f"  Match group: '{match.group()}'")

# Test search instead of match
for i, pattern in enumerate(patterns):
    search = re.search(pattern, test_line, re.I)
    print(f"Search {i+1}: {pattern} -> {'MATCH' if search else 'NO MATCH'}")
    if search:
        print(f"  Search group: '{search.group()}'")