#!/usr/bin/env python3
"""
Test script to verify the converter improvements
"""

import json
from converter import convert_text_to_robot_ops, validate_execution_plan

# Sample protocol with pH monitoring and titration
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

def test_converter():
    print("Testing improved converter...")
    
    # Convert protocol
    result = convert_text_to_robot_ops(test_protocol)
    
    # Validate the plan
    errors = validate_execution_plan(result)
    
    print(f"Generated {len(result.get('steps', []))} steps")
    print(f"Found {len(errors)} validation errors")
    
    if errors:
        print("Validation errors:")
        for error in errors:
            print(f"  - {error}")
    
    # Check for our new improvements
    improvements_found = []
    
    # Check if pH monitoring was detected
    ph_steps = [s for s in result.get('steps', []) if s.get('action') == 'monitor_ph']
    if ph_steps:
        improvements_found.append(f"✓ pH monitoring detected ({len(ph_steps)} steps)")
    
    # Check if titration control was detected
    titration_steps = [s for s in result.get('steps', []) if s.get('action') == 'titrate_to_ph']
    if titration_steps:
        improvements_found.append(f"✓ Titration control detected ({len(titration_steps)} steps)")
    
    # Check if new devices are included
    devices = result.get('devices', {})
    if 'ph_meter_id' in devices:
        improvements_found.append(f"✓ pH meter device added ({devices['ph_meter_id']})")
    if 'autotitrator_id' in devices:
        improvements_found.append(f"✓ Autotitrator device added ({devices['autotitrator_id']})")
    
    # Check vessel content tracking
    detailed_contents = result.get('vessel_contents_detailed', {})
    if detailed_contents:
        improvements_found.append(f"✓ Vessel content tracking enabled ({len(detailed_contents)} vessels tracked)")
    
    print("\nImprovements detected:")
    for improvement in improvements_found:
        print(f"  {improvement}")
    
    # Save result for inspection
    with open('test_output.json', 'w') as f:
        json.dump(result, f, indent=2)
    print(f"\nFull result saved to test_output.json")
    
    return len(errors) == 0

if __name__ == "__main__":
    success = test_converter()
    if success:
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed. Check validation errors above.")