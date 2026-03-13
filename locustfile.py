"""
n11.com Search Module — Load Test (Locust)
==========================================

Author : Batuhan Tanriverdi
Date   : March 2026

This file contains Locust-based load-test scenarios that exercise
the header search module of n11.com.

Run (Web UI):
    locust -f locustfile.py --host=https://www.n11.com

    Open http://localhost:8089 and start with 1 user.

Run (Headless CLI):
    locust -f locustfile.py --host=https://www.n11.com \
           --users 1 --spawn-rate 1 --run-time 1m --headless
"""

import random
import string
from locust import HttpUser, task, between, tag


# ─── Search keywords used across scenarios ──────────────────────────
POPULAR_KEYWORDS = [
    "laptop",
    "telefon",
    "ayakkabı",
    "kazak",
    "kulaklık",
    "tablet",
    "çanta",
    "parfüm",
    "saat",
    "mont",
]

NONSENSE_KEYWORD = "xyzqwerty123456789abcde"


class N11SearchUser(HttpUser):
    """
    Virtual user that tests the n11.com search module.
    Waits 1-3 seconds between each task to simulate realistic behavior.
    """

    wait_time = between(1, 3)

    # Standard headers to mimic a real browser
    default_headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/123.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
    }

    # ─── Scenario 1: Homepage Load ───────────────────────────────────
    @tag("homepage")
    @task(2)
    def load_homepage(self):
        """Verify that the homepage loads successfully."""
        with self.client.get(
            "/",
            headers=self.default_headers,
            name="01 - Homepage",
            catch_response=True,
        ) as response:
            if response.status_code == 200 and "n11" in response.text.lower():
                response.success()
            else:
                response.failure(
                    f"Homepage failed to load - Status: {response.status_code}"
                )

    # ─── Scenario 2: Single Keyword Search ──────────────────────────
    @tag("search", "single")
    @task(3)
    def search_single_keyword(self):
        """Search for 'laptop' via the header search bar."""
        with self.client.get(
            "/arama?q=laptop",
            headers=self.default_headers,
            name="02 - Single Search (laptop)",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Search failed - Status: {response.status_code}"
                )

    # ─── Scenario 3: Popular Keyword Search ──────────────────────────
    @tag("search", "popular")
    @task(3)
    def search_popular_keyword(self):
        """Pick a random popular keyword and perform a search."""
        keyword = random.choice(POPULAR_KEYWORDS)
        with self.client.get(
            f"/arama?q={keyword}",
            headers=self.default_headers,
            name="03 - Popular Search (random)",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Popular search failed [{keyword}] - Status: {response.status_code}"
                )

    # ─── Scenario 4: Search Results Pagination ───────────────────────
    @tag("search", "pagination")
    @task(2)
    def search_with_pagination(self):
        """Navigate from page 1 to page 2 of search results."""
        keyword = random.choice(POPULAR_KEYWORDS)

        # Page 1
        self.client.get(
            f"/arama?q={keyword}",
            headers=self.default_headers,
            name="04a - Pagination: Page 1",
        )

        # Page 2
        with self.client.get(
            f"/arama?q={keyword}&pg=2",
            headers=self.default_headers,
            name="04b - Pagination: Page 2",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Pagination failed [{keyword}] pg=2 - Status: {response.status_code}"
                )

    # ─── Scenario 5: Sorting Search Results ──────────────────────────
    @tag("search", "sort")
    @task(1)
    def search_with_sorting(self):
        """Apply lowest-price sorting to search results."""
        with self.client.get(
            "/arama?q=laptop&srt=PRICE_LOW",
            headers=self.default_headers,
            name="05 - Sort (low price)",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Sorting failed - Status: {response.status_code}"
                )

    # ─── Scenario 6: Empty Search Query ───────────────────────────────
    @tag("search", "edge")
    @task(1)
    def search_empty_query(self):
        """Test system behavior with an empty search query."""
        with self.client.get(
            "/arama?q=",
            headers=self.default_headers,
            name="06 - Empty Search",
            catch_response=True,
        ) as response:
            # Empty search may return 200 or redirect
            if response.status_code in (200, 301, 302):
                response.success()
            else:
                response.failure(
                    f"Empty search unexpected response - Status: {response.status_code}"
                )

    # ─── Scenario 7: Special Characters / XSS Search ────────────────
    @tag("search", "edge")
    @task(1)
    def search_special_characters(self):
        """Verify the system sanitizes special/malicious characters."""
        with self.client.get(
            "/arama?q=%3Cscript%3Ealert(1)%3C%2Fscript%3E",
            headers=self.default_headers,
            name="07 - Special Chars Search",
            catch_response=True,
        ) as response:
            if response.status_code in (200, 400, 403):
                # Script tag must not be rendered
                if "<script>alert(1)</script>" in response.text:
                    response.failure("XSS vulnerability detected!")
                else:
                    response.success()
            else:
                response.failure(
                    f"Special char search failed - Status: {response.status_code}"
                )

    # ─── Scenario 8: Long Search Query ───────────────────────────────
    @tag("search", "edge")
    @task(1)
    def search_long_query(self):
        """Send a search query longer than 200 characters."""
        long_query = "test " * 50  # ~250 characters
        with self.client.get(
            f"/arama?q={long_query.strip()}",
            headers=self.default_headers,
            name="08 - Long Query Search",
            catch_response=True,
        ) as response:
            if response.status_code in (200, 414, 400):
                response.success()
            else:
                response.failure(
                    f"Long query unexpected response - Status: {response.status_code}"
                )

    # ─── Scenario 9: Full User Search Flow (E2E) ────────────────────
    @tag("flow")
    @task(2)
    def full_search_flow(self):
        """
        Realistic end-to-end user flow:
        1. Open homepage
        2. Perform a search
        3. Navigate to page 2 of results
        """
        keyword = random.choice(POPULAR_KEYWORDS)

        # Step 1: Homepage
        self.client.get(
            "/",
            headers=self.default_headers,
            name="09a - Flow: Homepage",
        )

        # Step 2: Search
        self.client.get(
            f"/arama?q={keyword}",
            headers=self.default_headers,
            name="09b - Flow: Search",
        )

        # Step 3: Page 2
        with self.client.get(
            f"/arama?q={keyword}&pg=2",
            headers=self.default_headers,
            name="09c - Flow: Page 2",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Flow failed [{keyword}] - Status: {response.status_code}"
                )

    # ─── Scenario 10: No-Results Search ──────────────────────────────
    @tag("search", "edge")
    @task(1)
    def search_no_results(self):
        """Search with a nonsensical keyword that returns no products."""
        with self.client.get(
            f"/arama?q={NONSENSE_KEYWORD}",
            headers=self.default_headers,
            name="10 - No Results Search",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"No-results search failed - Status: {response.status_code}"
                )
