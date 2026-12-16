# Interface Specification — Simulated Sensor Monitor

**Internship:** Embedded Systems Internship  
**Task:** 01 — Define Interfaces  
**Project:** Sensor Monitor (simulated)

## 1. Purpose and scope
This document defines the data interface for the supplied fictional sensor-monitor practice dataset. It is a software/data interface specification only; it does not connect to physical sensors or production systems.

## 2. Input record schema

| Field | Type | Required | Definition / interface rule |
|---|---|---:|---|
| `sample_id` | string | Yes | Synthetic sample identifier. Preserve as text; do not convert to a number. |
| `timestamp` | string (ISO 8601) | Yes | Date/time in the supplied format, e.g. `2026-01-01T08:00:00Z`. `Z` denotes UTC. |
| `sensor` | string / enum | Yes | Sensor kind. Allowed values in supplied data: `voltage`, `current`, `temperature`. |
| `value` | number | Yes | Fictional sensor reading. Unit is assigned by the project assumption below. |
| `threshold` | number | Yes | Comparison/reference threshold in the same unit as `value` for that sensor. |
| `status` | string / enum | Yes | Supplied state label. Allowed values observed: `open`, `pending`, `closed`. No automatic status transition is inferred. |

## 3. Units — documented project assumptions
The supplied data dictionary calls `value` and `threshold` “fictional practice value” and does **not** specify physical units. To make the interface explicit, this project adopts the following clearly labelled assumptions:

| `sensor` | Assumed unit for `value` and `threshold` |
|---|---|
| `voltage` | volts (V) |
| `current` | amperes (A) |
| `temperature` | degrees Celsius (°C) |

These are interface conventions for this simulated exercise, not verified characteristics of real hardware. Confirm units with a device specification before using real sensor data.

## 4. Validation constraints
1. All six fields must be present and non-empty.
2. `sample_id` must be treated as text.
3. `timestamp` must be parseable as ISO 8601 date/time; supplied timestamps use UTC `Z`.
4. `sensor` must be one of `voltage`, `current`, `temperature`.
5. `value` and `threshold` must be numeric and non-negative in this exercise.
6. `status` must be one of `open`, `pending`, `closed`.
7. `value` and `threshold` must use the same assumed unit for a given sensor type.
8. Missing values must be reported, never silently replaced with zero or another default.

## 5. Interface flow
`practice-data.csv` (original input) → schema/constraint validation → `working_output.csv` (separate preserved working copy)  
Validation outcomes are recorded in `validation_results.csv` and `validation_evidence.txt`.

## 6. Source field meanings
Field names and source meanings follow the supplied `data-dictionary.csv`. The dictionary does not define physical units, numeric ranges, status-transition logic, sampling frequency guarantees, or hardware accuracy. The unit mapping and non-negative numeric rule above are project assumptions added for a reproducible simulated validation.
