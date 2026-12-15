# StubHub API endpoint reference and client usage

This reference lists all 11 public StubHub API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/stubhub`, `crawlora-stubhub`, and `crawlora-stubhub` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape StubHub locally; Crawlora is independent from and not endorsed by StubHub or its owners.

The package tracks the public API contract revision `sha256:190ecdeba26ee5719bd2eed17916c8f05e600dc70b0b5a4f9f8adfbd9d41cc00` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `stubhub`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `carousel` | `carousel` | `stubhub.carousel` | `GET /stubhub/carousel` | `performer_slug` (query, required), `performer_id` (query, required), `top_level_category_id` (query, required; values: `1`, `2`, `3`), `category_id` (query, required), `lat` (query, required), `lon` (query, required), `max` (query, optional) | List StubHub performer discovery carousels |
| `categories` | `categories` | `stubhub.categories` | `GET /stubhub/categories` | `lat` (query, required), `lon` (query, required), `from` (query, optional), `to` (query, optional) | List StubHub's location-scoped category prices |
| `categoryEvents` | `category_events` | `stubhub.category_events` | `GET /stubhub/category-events` | `category_id` (query, required), `lat` (query, required), `lon` (query, required), `from` (query, optional), `to` (query, optional), `page` (query, optional), `radius_miles` (query, optional), `include_parking_passes` (query, optional) | List StubHub events in one category near a location |
| `explore` | `explore` | `stubhub.explore` | `GET /stubhub/explore` | `lat` (query, required), `lon` (query, required), `from` (query, optional), `to` (query, optional), `price_min` (query, optional), `price_max` (query, optional), `top_level_category_id` (query, optional; values: `0`, `1`, `2`, `3`), `category_id` (query, optional) | Discover StubHub events near a location |
| `navigationCategories` | `navigation_categories` | `stubhub.navigation_categories` | `GET /stubhub/navigation-categories` | `category_id` (query, required; values: `1`, `2`, `3`) | List StubHub's complete top-level navigation tree |
| `performerEvents` | `performer_events` | `stubhub.performer_events` | `GET /stubhub/performer-events` | `performer_slug` (query, required), `performer_id` (query, required) | List a StubHub performer or team's upcoming events |
| `search` | `search` | `stubhub.search` | `GET /stubhub/search` | `query` (query, required) | Search StubHub for performers, events, and groupings |
| `suggestedSearches` | `suggested_searches` | `stubhub.suggested_searches` | `GET /stubhub/suggested-searches` | — | List StubHub's current search suggestions |
| `trending` | `trending` | `stubhub.trending` | `GET /stubhub/trending` | `top_level_category_id` (query, optional; values: `0`, `1`, `2`, `3`) | List StubHub's currently-featured trending performers |
| `trendingEvents` | `trending_events` | `stubhub.trending_events` | `GET /stubhub/trending-events` | `top_level_category_id` (query, optional; values: `0`, `1`, `2`, `3`), `page` (query, optional) | List StubHub's currently-trending individual events |
| `venueEvents` | `venue_events` | `stubhub.venue_events` | `GET /stubhub/venue-events` | `venue_slug` (query, required), `venue_id` (query, required) | List a StubHub venue's upcoming events |

## Client forms

- JavaScript: import `StubHubClient` (also exported as `Client`) from `@crawlora-org/stubhub`; use `new StubHubClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `StubHubClient` (also exported as `Client`) from `crawlora_stubhub`; use `with StubHubClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncStubHubClient`, used with `async with` and `await`.
- Rust: add `crawlora-stubhub` with Cargo; import `Client` and the generated operation parameter struct, then call `client.stubhub.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
