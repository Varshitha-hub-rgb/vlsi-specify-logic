# Specify Logic — Simulated Digital Controller

## 1. Purpose
This submission specifies the logic that matches the 16 supplied practice records and documents assumptions and validation checks. The scenario and all tests are fictional practice data.

## 2. Input fields
- `case_id`: synthetic case identifier; preserve as text.
- `reset`: binary reset input, allowed values 0 or 1.
- `enable`: binary enable input, allowed values 0 or 1.
- `input_a`: binary input A, allowed values 0 or 1.
- `input_b`: binary input B, allowed values 0 or 1.
- `expected_output`: output expected by the supplied practice data.

No units are specified in the data dictionary.

## 3. Logic inferred from supplied data
The only supplied row with output 1 is T08 (`reset=0`, `enable=1`, `input_a=1`, `input_b=1`). All other 15 rows have output 0.

Boolean expression:
`Y = NOT reset AND enable AND input_a AND input_b`

Equivalent expression:
`Y = ~reset & enable & input_a & input_b`

This expression matches all 16 supplied records.

## 4. Truth table
See `truth_table.csv`. It includes all 16 combinations of the four binary inputs.

## 5. Clock and reset assumptions
- No clock field or clock behavior is supplied. For this specification, treat the logic as combinational: Y is calculated from the current input values, with no state or memory.
- Assume reset is active-high because every supplied row with `reset=1` has output 0. In the inferred expression, reset=1 forces Y=0.
- Assume enable is active-high: enable=0 forces Y=0.
- Inputs must be binary values 0 or 1. Missing values are not silently converted to 0; they are rejected as invalid before evaluating the output.
- These are documented assumptions/inferences, not all explicitly guaranteed by the data dictionary. If the internship supervisor supplies a different timing/reset specification, update this report and the logic accordingly.

## 6. Validation
See `validation-results.csv`.
- T01: normal valid input; the rule produces output 1.
- T02: synthetic missing-input test; input_a is blank, so validation rejects the record and does not evaluate Y.
- T03: synthetic constraint-violation test; reset=2 is outside {0,1}, so validation rejects the record and does not evaluate Y.

The three cases were executed using the included local Python validator (`validate_logic.py`). The captured console output is saved in `validation-log.txt`. T02 and T03 test the input-validation policy, not a physical circuit or FPGA. The validation results therefore demonstrate software-level rule checking only, not hardware/simulator behavior.

## 7. Original-to-output workflow
1. Preserve the supplied `practice-data.csv`, `validation-template.csv`, and `data-dictionary.csv` unchanged in the original-input folder.
2. Create a separate working copy; do not overwrite original files.
3. Read the field meanings from `data-dictionary.csv`.
4. Derive the candidate Boolean expression from the 16 supplied rows.
5. Enumerate all 16 combinations in `truth_table.csv`.
6. Record normal, missing-input, and invalid-range checks in `validation-results.csv`.
7. Run `python validate_logic.py` in a Python 3 environment and compare its console output with `validation-log.txt`.
8. Review that the expression matches every supplied practice row and that synthetic cases are clearly labeled.

## 8. Limitations
- The files do not define a clock, clock edge, synchronous/asynchronous reset, propagation delay, or hardware implementation.
- The expression is inferred from the supplied truth table; confirm it with the supervisor if a separate functional specification exists.
- Validation results are local Python software checks, not FPGA or physical-hardware measurements.
- The Python script validates one normal case, one missing-input case, and one out-of-range case. It is not a substitute for RTL simulation if the reviewer requires HDL simulation evidence.
