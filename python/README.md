# crawlora-stubhub — StubHub API client for Python

Python client for Crawlora's hosted StubHub API. It exposes 11 API endpoints covering ticketed event search, category browse, trending events, and venue and performer schedules. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-homepage); the package does not run a browser or scrape
StubHub locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
StubHub or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-pricing)

## Install

```sh
python -m pip install crawlora-stubhub
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_stubhub import StubHubClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StubHubClient(api_key=api_key) as client:
    result_1 = client.search(query='basketball')
    print(result_1)
    result_2 = client.suggested_searches()
    print(result_2)
```

The package also exports `Client` as an alias for `StubHubClient`. Operation
methods are available directly in snake_case and through the `stubhub`
group. The async package client is `AsyncStubHubClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_stubhub import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='basketball')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/examples/python.py) for a complete usage example.

## Supported StubHub API endpoints

This package exposes every route below through direct snake_case methods and the `stubhub` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/stubhub/carousel` | `stubhub-carousel` | List StubHub performer discovery carousels |
| `GET` | `/stubhub/categories` | `stubhub-categories` | List StubHub's location-scoped category prices |
| `GET` | `/stubhub/category-events` | `stubhub-category-events` | List StubHub events in one category near a location |
| `GET` | `/stubhub/explore` | `stubhub-explore` | Discover StubHub events near a location |
| `GET` | `/stubhub/navigation-categories` | `stubhub-navigation-categories` | List StubHub's complete top-level navigation tree |
| `GET` | `/stubhub/performer-events` | `stubhub-performer-events` | List a StubHub performer or team's upcoming events |
| `GET` | `/stubhub/search` | `stubhub-search` | Search StubHub for performers, events, and groupings |
| `GET` | `/stubhub/suggested-searches` | `stubhub-suggested-searches` | List StubHub's current search suggestions |
| `GET` | `/stubhub/trending` | `stubhub-trending` | List StubHub's currently-featured trending performers |
| `GET` | `/stubhub/trending-events` | `stubhub-trending-events` | List StubHub's currently-trending individual events |
| `GET` | `/stubhub/venue-events` | `stubhub-venue-events` | List a StubHub venue's upcoming events |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
