# SWYNEX Technologies — Internship Task 01: Define Interfaces

## Project
Simulated Sensor Monitor. This is a fictional practice exercise using only the supplied synthetic dataset.

## Files
- `interface_spec.md` — interface fields, assumed units, constraints and flow.
- `original_input.csv` — unchanged copy of the supplied practice data.
- `working_output.csv` — separate working copy; the six source fields and values are preserved.
- `validation_results.csv` — three required validation cases, expected/observed results and evidence.
- `validation_evidence.txt` — readable test log with actual outcomes.
- `validate.py` — reproducible local validation script.
- `data_dictionary_reference.csv` — supplied data dictionary copied for reference.

## Tools and setup
- Python 3
- pandas
- Run from this folder: `python validate.py`

No network, credentials, real accounts, physical devices or production systems are used.

## Workflow
1. Read `original_input.csv` and the supplied data dictionary.
2. Record assumptions before validation in `interface_spec.md`.
3. Validate the normal supplied dataset.
4. Validate a zero-row input as the missing/empty-input case.
5. Validate a synthetic record with a negative reading as a constraint-violation case.
6. Save the unchanged working copy and validation evidence.

## Assumptions and decisions
- The source dictionary does not state physical units. For interface completeness only, voltage is mapped to V, current to A, and temperature to °C. These are explicit simulation assumptions, not source-provided facts.
- `value` and `threshold` use the same assumed unit for each sensor type.
- Non-negative numeric readings/thresholds are required for this exercise.
- Accepted sensor names are those present in the supplied data: voltage, current, temperature.
- Accepted status labels are those present in the supplied data: open, pending, closed.
- Status is treated as a supplied label. No status is recalculated from threshold because the source does not define such logic.
- Missing values are not imputed or silently replaced.

## Results
The supplied practice file contains 24 records and 6 fields. The validation script checks all six required fields, sensor/status values, ISO timestamps, numeric values and non-negative constraints. See `validation_results.csv` and `validation_evidence.txt`.

## Limitations
- This is not connected to physical sensors.
- Sensor ranges, calibration, accuracy, electrical interfaces, sampling rate and fault/status transition rules are not specified by the supplied materials.
- Unit mapping and non-negative constraints are assumptions for this simulated task and must be confirmed before real deployment.
