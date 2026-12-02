"""
Use Cases: Phone Book, Voting and Cache
1. Phone book: map a name to a number (put and get).
2. Voting booth: let each person vote only once.
3. Cache: remember pages so the server is asked only once per url.

Answer:
check_voter("tom")   -> let them vote!
check_voter("mike")  -> let them vote!
check_voter("mike")  -> kick them out!

Cache: 7 requests for 3 pages -> 3 server calls (misses), 4 hits.

Time: O(1) average per lookup, Space: O(n)
"""


def check_voter(voted: dict, name: str) -> str:
    if voted.get(name):
        return "kick them out!"

    voted[name] = True
    return "let them vote!"


class PageCache:
    def __init__(self):
        self.cache = {}
        self.server_calls = 0

    def get_data_from_server(self, url: str) -> str:
        self.server_calls += 1
        return f"<html>{url}</html>"

    def get_page(self, url: str) -> str:
        if url in self.cache:
            return self.cache[url]

        data = self.get_data_from_server(url)
        self.cache[url] = data

        return data


if __name__ == "__main__":
    # Test 1 — phone book
    phone_book = {}
    phone_book["jenny"] = "867-5309"
    phone_book["emergency"] = "911"

    assert phone_book["jenny"] == "867-5309"
    assert phone_book.get("bob") is None
    assert "emergency" in phone_book

    # Test 2 — voting with a dict
    voted = {}

    assert check_voter(voted, "tom") == "let them vote!"
    assert check_voter(voted, "mike") == "let them vote!"
    assert check_voter(voted, "mike") == "kick them out!"

    # Test 3 — same thing with a set
    voted_set = set()
    voted_set.add("tom")

    assert "tom" in voted_set
    assert "mike" not in voted_set

    # Test 4 — cache: 7 requests, 3 different pages
    site = PageCache()
    requests = ["/", "/about", "/", "/news", "/", "/about", "/news"]

    for url in requests:
        assert site.get_page(url) == f"<html>{url}</html>"

    hits = len(requests) - site.server_calls

    assert site.server_calls == 3
    assert hits == 4

    print("Challenge 2 passed!")
