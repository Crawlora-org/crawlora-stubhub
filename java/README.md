# Crawlora StubHub API client for Java

The official Java client for Crawlora's hosted StubHub API. It exposes 11 endpoints covering ticketed event search, category browse, trending events, and venue and performer schedules. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-stubhub</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-console) to get an API key.

```java
import net.crawlora.stubhub.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "basketball")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported StubHub API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-stubhub/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-stubhub)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-java-api-docs)
