#!/usr/bin/env python3
"""
Debug script for step extraction with debug prints
"""

import re

test_protocol = """
# Magnetite Nanoparticle Synthesis

1. **Hardware & Glassware:**
- Round-bottom flask (100 mL)
- 15 mL centrifuge tube rack
- Water bath
- Autotitrator
- Vacuum filtration setup
- Oven

2. **Procedure:**

1. Weigh 58 mg of copper(II) acetate into a 100 mL round-bottom flask.

2. Add 10 mL of deionized water to the flask and stir the solution.

3. Heat the solution to 45°C while stirring.

4. Using an autotitrator, slowly add 0.1 M NaOH solution at a rate of 5 mL/min.

5. Monitor the pH of the solution throughout the titration process.

6. Stop the addition of NaOH once the pH reaches 12.

7. After reaching the desired pH, filter the precipitated solution under vacuum to collect the solid magnetite nanoparticles.

8. Dry the collected solid in an oven at 50°C for 24 hours to remove excess water.
"""

def debug_extract_steps(markdown_text: str) -> list:
    lines = markdown_text.splitlines()
    in_proc = False
    steps = []
    buf = []
    
    for i, line in enumerate(lines):
        print(f"Line {i+1}: '{line}' -> in_proc={in_proc}")
        
        # Test the pattern
        pattern_match = re.match(r"^\s*(?:##?\s*)?\d+\.\s*\*\*Procedure\*\*:?\s*$", line, re.I)
        if pattern_match:
            print(f"  PROCEDURE MATCH: {pattern_match.group()}")
            in_proc = True
            continue
            
        if in_proc:
            if re.match(r"\s*\d+\.\s", line):
                print(f"  STEP MATCH: {line}")
                if buf:
                    steps.append(" ".join(buf).strip())
                    buf = []
                buf.append(re.sub(r"^\s*\d+\.\s*", "", line).strip())
            else:
                if line.strip() and not line.strip().startswith("```"):
                    print(f"  CONTINUATION: {line}")
                    buf.append(line.strip())
    
    if buf:
        steps.append(" ".join(buf).strip())
    
    return steps

print("Testing step extraction...")
steps = debug_extract_steps(test_protocol)
print(f"\nExtracted {len(steps)} steps:")
for i, step in enumerate(steps, 1):
    print(f"{i}. {step}")