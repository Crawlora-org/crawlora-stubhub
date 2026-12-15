# Crawlora StubHub API client for PHP (`crawlora/stubhub`)

This PHP package calls Crawlora's hosted StubHub API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering ticketed event search, category browse, trending events, and venue and performer schedules. It does not call or scrape StubHub directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-pricing)

## Install

```sh
composer require crawlora/stubhub
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Stubhub\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("stubhub-search", ['query' => 'basketball']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported StubHub API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-stubhub). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md).
