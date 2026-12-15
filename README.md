# StubHub clients for Crawlora

Official Crawlora client packages for the hosted StubHub API. Access 11 API endpoints covering ticketed event search, category browse, trending events, and venue and performer schedules from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape StubHub locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by StubHub or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/stubhub`](javascript/README.md)
- Python: [`crawlora-stubhub`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-stubhub`](go.mod)
- Ruby: [`crawlora-stubhub`](ruby/README.md)
- Java: [`net.crawlora:crawlora-stubhub:0.1.0`](java/README.md)
- PHP: [`crawlora/stubhub`](php/README.md)
- Rust: [`crawlora-stubhub`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public StubHub API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
