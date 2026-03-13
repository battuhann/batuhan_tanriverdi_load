# n11.com Search Module — Load Test

> **Author:** Batuhan Tanriverdi  
> **Date:** March 2026

## Overview

This project contains load test scenarios for the **search module** in the header of [https://www.n11.com/](https://www.n11.com/). The tests simulate a user typing a keyword into the search bar, viewing the results page, and navigating through pagination. All scenarios are implemented with **Locust** (Python).

## Project Structure

```
batuhan_tanriverdi_load/
├── locustfile.py          # Locust load-test scenarios (10 scenarios)
├── requirements.txt       # Python dependencies
├── TEST_SCENARIOS.md      # Detailed test-scenario documentation
└── README.md              # This file
```

## Prerequisites

- Python 3.10+
- pip

## Installation

```bash
pip install -r requirements.txt
```

## Running the Tests

### Web UI (Recommended)

```bash
locust -f locustfile.py --host=https://www.n11.com
```

Open [http://localhost:8089](http://localhost:8089) in your browser.
- **Number of users:** `1`
- **Spawn rate:** `1`
- Click **Start swarming**.

### Headless (CLI)

```bash
locust -f locustfile.py --host=https://www.n11.com \
       --users 1 --spawn-rate 1 --run-time 1m --headless
```

### Running Specific Scenarios by Tag

```bash
# Search scenarios only
locust -f locustfile.py --host=https://www.n11.com --tags search \
       --users 1 --spawn-rate 1 --headless --run-time 1m

# End-to-end user flow only
locust -f locustfile.py --host=https://www.n11.com --tags flow \
       --users 1 --spawn-rate 1 --headless --run-time 1m

# Edge-case scenarios only
locust -f locustfile.py --host=https://www.n11.com --tags edge \
       --users 1 --spawn-rate 1 --headless --run-time 1m
```

## Test Scenarios Summary

| #  | Scenario                           | Tag                | Weight |
|----|------------------------------------|--------------------|--------|
| 01 | Homepage Load                      | homepage           | 2      |
| 02 | Single Keyword Search              | search, single     | 3      |
| 03 | Popular Keyword Search (random)    | search, popular    | 3      |
| 04 | Pagination (Page 1 → Page 2)      | search, pagination | 2      |
| 05 | Sorting (Low Price)                | search, sort       | 1      |
| 06 | Empty Search Query                 | search, edge       | 1      |
| 07 | Special Characters / XSS           | search, edge       | 1      |
| 08 | Long Query String (200+ chars)     | search, edge       | 1      |
| 09 | Full User Search Flow (E2E)        | flow               | 2      |
| 10 | No-Results Search                  | search, edge       | 1      |

For detailed scenario descriptions see [TEST_SCENARIOS.md](TEST_SCENARIOS.md).

## Success Criteria

| Metric                  | Threshold   |
|-------------------------|-------------|
| Average Response Time   | < 3 seconds |
| 95th Percentile         | < 5 seconds |
| Error Rate              | < 1 %       |
| HTTP 200 Rate           | > 99 %      |
