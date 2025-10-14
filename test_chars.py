#!/usr/bin/env python3
"""
Test character encoding
"""

test_line = "2. **Procedure:**"
print(f"Line: '{test_line}'")
print(f"Length: {len(test_line)}")
print("Character by character:")
for i, char in enumerate(test_line):
    print(f"  {i}: '{char}' (ord={ord(char)})")

import re

# Try simple patterns first
patterns = [
    r"Procedure",
    r"\*\*Procedure\*\*",
    r"^\d+\.\s*\*\*Procedure\*\*",
]

for pattern in patterns:
    if re.search(pattern, test_line):
        print(f"✓ Pattern '{pattern}' matches")
    else:
        print(f"✗ Pattern '{pattern}' doesn't match")

# Check if the asterisks are the issue
test_line2 = "2. **Procedure:**"
print(f"\nTest line 2: '{test_line2}'")
print("Raw repr:", repr(test_line2))