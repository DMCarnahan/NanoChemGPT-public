#!/usr/bin/env python3
"""
Debug script for step extraction
"""

from converter import extract_steps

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

print("Original protocol:")
print(test_protocol)
print("\n" + "="*50 + "\n")

steps = extract_steps(test_protocol)
print(f"Extracted {len(steps)} steps:")
for i, step in enumerate(steps, 1):
    print(f"{i}. {step}")