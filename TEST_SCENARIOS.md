# n11.com Search Module — Load Test Scenarios

> **Author:** Batuhan Tanriverdi  
> **Date:** March 2026

## Overview

This document defines the load-test scenarios for the **search module** located in the header of **n11.com**. The tests cover searching for products through the header search bar and listing/paginating the results.

---

## Test Environment

| Parameter          | Value                          |
|--------------------|--------------------------------|
| **Target URL**     | https://www.n11.com            |
| **Search Endpoint**| /arama?q={search_term}         |
| **Users**          | 1                              |
| **Tool**           | Locust (Python)                |

---

## Test Scenarios

### Scenario 1: Homepage Load

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Verify the homepage loads successfully before any search is performed |
| **Endpoint**   | `GET /`                                                            |
| **Expected**   | HTTP 200 response; response time within acceptable range           |
| **Validation** | Response body contains the string "n11"                            |

---

### Scenario 2: Single Keyword Search

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Search with a single keyword typed into the header search bar      |
| **Endpoint**   | `GET /arama?q=laptop`                                              |
| **Expected**   | HTTP 200 response; search results are listed                       |
| **Validation** | Response body contains "laptop" or product listing elements        |

---

### Scenario 3: Popular Keyword Search

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Measure search performance using popular keywords on n11.com       |
| **Endpoint**   | `GET /arama?q={popular_keyword}`                                   |
| **Keywords**   | "laptop", "telefon", "ayakkabi", "kazak", "kulaklık", "tablet", "çanta", "parfüm", "saat", "mont" |
| **Expected**   | HTTP 200 response; results returned successfully for each keyword  |
| **Validation** | Response body contains the search term or product results          |

---

### Scenario 4: Search Results Pagination

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Navigate to page 2 of search results and measure pagination performance |
| **Endpoint**   | `GET /arama?q=laptop&pg=2`                                        |
| **Expected**   | HTTP 200 response; page 2 results load successfully                |
| **Validation** | Response body contains product listing elements                    |

---

### Scenario 5: Sorting Search Results

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Apply a sort filter (lowest price) on search results               |
| **Endpoint**   | `GET /arama?q=laptop&srt=PRICE_LOW`                               |
| **Expected**   | HTTP 200 response; sorted results are returned                     |
| **Validation** | Response body contains product listing elements                    |

---

### Scenario 6: Empty Search Query

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Verify system behavior when an empty query is submitted            |
| **Endpoint**   | `GET /arama?q=`                                                    |
| **Expected**   | HTTP 200 or redirect; error message or homepage returned           |
| **Validation** | System does not crash and responds gracefully                      |

---

### Scenario 7: Special Characters / XSS Search

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Test system behavior when special/malicious characters are entered  |
| **Endpoint**   | `GET /arama?q=<script>alert(1)</script>`                           |
| **Expected**   | HTTP 200 response; XSS payload is sanitized                       |
| **Validation** | Script tag is NOT rendered in the response body                    |

---

### Scenario 8: Long Search Query

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Send a search query longer than 200 characters                     |
| **Endpoint**   | `GET /arama?q={200+ character string}`                             |
| **Expected**   | HTTP 200 or 414 response; system does not crash                    |
| **Validation** | Server does not time out and returns an appropriate response       |

---

### Scenario 9: Full User Search Flow (E2E)

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Simulate a realistic user flow: Homepage → Search → Page 2         |
| **Steps**      | 1. Open homepage (`GET /`) <br> 2. Search (`GET /arama?q=telefon`) <br> 3. Go to page 2 (`GET /arama?q=telefon&pg=2`) |
| **Expected**   | HTTP 200 for every step                                            |
| **Validation** | The entire flow completes without interruption                     |

---

### Scenario 10: No-Results Search

| Field          | Detail                                                             |
|----------------|--------------------------------------------------------------------|
| **Objective**  | Search with a nonsensical keyword that returns no products         |
| **Endpoint**   | `GET /arama?q=xyzqwerty123456789`                                 |
| **Expected**   | HTTP 200 response; a "no results found" type message               |
| **Validation** | System displays an appropriate message and does not crash          |

---

## Success Criteria

| Metric                  | Threshold   |
|-------------------------|-------------|
| Average Response Time   | < 3 seconds |
| 95th Percentile         | < 5 seconds |
| Error Rate              | < 1%        |
| HTTP 200 Rate           | > 99%       |
