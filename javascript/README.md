# @crawlora-org/stubhub — StubHub API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted StubHub API.
It exposes 11 API endpoints for ticketed event search, category browse, trending events, and venue and performer schedules through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-homepage). It does not run a browser or scrape StubHub locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by StubHub or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-pricing)

## Install

```sh
npm install @crawlora-org/stubhub
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { StubHubClient } from "@crawlora-org/stubhub";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new StubHubClient({ apiKey });
const result1 = await client.search({ query: "basketball" });
console.log(result1);
const result2 = await client.suggestedSearches({});
console.log(result2);
```

The client also exports `Client` as an alias for `StubHubClient`. Operation
methods are available directly in camelCase and through the `stubhub`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported StubHub API endpoints

This package exposes each route below as a direct method and through the `stubhub` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
