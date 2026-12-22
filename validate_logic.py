#!/usr/bin/env python3
"""Local validation for the fictional Specify Logic assignment."""
def evaluate(row):
    required = ("reset", "enable", "input_a", "input_b")
    for key in required:
        if key not in row or row[key] is None or str(row[key]).strip() == "":
            return None, f"REJECT: missing required field '{key}'"
        try:
            value = int(row[key])
        except (TypeError, ValueError):
            return None, f"REJECT: '{key}' must be 0 or 1"
        if value not in (0, 1):
            return None, f"REJECT: '{key}' must be 0 or 1; received {value}"
    reset, enable, a, b = (int(row[k]) for k in required)
    y = int((reset == 0) and (enable == 1) and (a == 1) and (b == 1))
    return y, f"ACCEPT: output_y={y}"

tests = [
    ("T01 normal", {"reset":0, "enable":1, "input_a":1, "input_b":1}, "output_y=1"),
    ("T02 missing input", {"reset":0, "enable":1, "input_a":"", "input_b":1}, "reject missing input_a"),
    ("T03 constraint violation", {"reset":2, "enable":1, "input_a":1, "input_b":1}, "reject reset outside {0,1}"),
]
all_passed = True
print("Specify Logic — local validation run")
print("Logic: output_y = NOT reset AND enable AND input_a AND input_b")
print("Synthetic practice data only; no physical hardware was tested.")
for name, row, expected in tests:
    output, message = evaluate(row)
    if name == "T01 normal":
        passed = output == 1
        observed = f"output_y={output}"
    elif name == "T02 missing input":
        passed = output is None and "missing required field" in message
        observed = message
    else:
        passed = output is None and "must be 0 or 1" in message
        observed = message
    all_passed = all_passed and passed
    print(f"{name}: expected={expected}; observed={observed}; result={'PASS' if passed else 'FAIL'}")
print(f"SUMMARY: {'PASS' if all_passed else 'FAIL'} ({len(tests)} checks)")
if not all_passed:
    raise SystemExit(1)
