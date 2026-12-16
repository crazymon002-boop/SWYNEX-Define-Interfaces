from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}

def validate(frame):
    errors = []
    if frame.empty:
        return False, ["Input contains zero records."]
    missing_columns = [c for c in REQUIRED if c not in frame.columns]
    if missing_columns:
        return False, [f"Missing required columns: {missing_columns}"]
    for col in REQUIRED:
        if frame[col].isna().any() or (frame[col].astype(str).str.strip() == "").any():
            errors.append(f"Required field '{col}' contains missing/empty values.")
    if not frame["sensor"].isin(SENSORS).all():
        errors.append("Sensor must be voltage, current, or temperature.")
    if not frame["status"].isin(STATUSES).all():
        errors.append("Status must be open, pending, or closed.")
    timestamps = pd.to_datetime(frame["timestamp"], errors="coerce", utc=True)
    if timestamps.isna().any():
        errors.append("One or more timestamps are not valid ISO date/time values.")
    for col in ["value", "threshold"]:
        numeric = pd.to_numeric(frame[col], errors="coerce")
        if numeric.isna().any():
            errors.append(f"'{col}' must contain numeric values.")
        elif (numeric < 0).any():
            errors.append(f"'{col}' must be non-negative.")
    return len(errors) == 0, errors

if __name__ == "__main__":
    source = pd.read_csv(HERE / "original_input.csv", dtype={"sample_id": "string"})
    ok, errors = validate(source)
    print(f"Normal supplied input: {'PASS' if ok else 'FAIL'}")
    print(f"Records: {len(source)}; fields: {len(source.columns)}")
    for e in errors: print(" -", e)

    empty = pd.DataFrame(columns=REQUIRED)
    ok_empty, empty_errors = validate(empty)
    print(f"Empty input: {'PASS (correctly rejected)' if not ok_empty else 'FAIL (unexpectedly accepted)'}")
    for e in empty_errors: print(" -", e)

    invalid = source.iloc[[0]].copy()
    invalid.loc[invalid.index[0], "value"] = -1
    ok_invalid, invalid_errors = validate(invalid)
    print(f"Negative value: {'PASS (correctly rejected)' if not ok_invalid else 'FAIL (unexpectedly accepted)'}")
    for e in invalid_errors: print(" -", e)
