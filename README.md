# Python Backend & Problem-Solving Scripts

A collection of clean, dependency-free Python scripts focused on backend data validation, REST API integration, CLI automation, and algorithmic problem-solving.

## Repository Contents

* **`data_cleaner.py`** — Safely filters and normalizes messy API user dictionaries using `.get()`, type checking, and `set()` deduplication (`O(n)` time).
* **`api_json_fetcher.py`** — Queries live weather telemetry from the Open-Meteo REST API with structured HTTP, timeout, and JSON error handling.
* **`automation_utils.py`** — Command-line utilities for auditing password strength and aggregating structured CSV expense records.
* **`algorithms.py`** — Implementations of Binary Search (`O(log n)`), Two-Pointer Palindrome validation (`O(1)` space), and Hash-Map Frequency counting.

## How to Run

Requires **Python 3.10+** (uses standard library modules only—no `pip install` needed):

```bash
python data_cleaner.py
python api_json_fetcher.py
python automation_utils.py
python algorithms.py
```
