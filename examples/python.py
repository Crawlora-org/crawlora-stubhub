import os

from crawlora_stubhub import StubHubClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StubHubClient(api_key=api_key) as client:
    search = client.search(query='basketball')
    print('search', search)
    suggested_searches = client.suggested_searches()
    print('suggested_searches', suggested_searches)
