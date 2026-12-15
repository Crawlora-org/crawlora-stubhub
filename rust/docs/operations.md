# Crawlora StubHub Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stubhub | `stubhub.carousel` | `stubhub-carousel` | `GET /stubhub/carousel` | `performer_slug` (query String required)<br>`performer_id` (query i64 required)<br>`top_level_category_id` (query String enum{1, 2, 3} required)<br>`category_id` (query i64 required)<br>`lat` (query f64 required)<br>`lon` (query f64 required)<br>`max` (query i64) | `ApiKeyAuth` | `StubhubCarouselResponse` |  |
| stubhub | `stubhub.categories` | `stubhub-categories` | `GET /stubhub/categories` | `lat` (query f64 required)<br>`lon` (query f64 required)<br>`from` (query String)<br>`to` (query String) | `ApiKeyAuth` | `StubhubCategoriesResponse` |  |
| stubhub | `stubhub.category_events` | `stubhub-category-events` | `GET /stubhub/category-events` | `category_id` (query i64 required)<br>`lat` (query f64 required)<br>`lon` (query f64 required)<br>`from` (query String)<br>`to` (query String)<br>`page` (query i64)<br>`radius_miles` (query i64)<br>`include_parking_passes` (query bool) | `ApiKeyAuth` | `StubhubCategoryEventsResponse` |  |
| stubhub | `stubhub.explore` | `stubhub-explore` | `GET /stubhub/explore` | `lat` (query f64 required)<br>`lon` (query f64 required)<br>`from` (query String)<br>`to` (query String)<br>`price_min` (query i64)<br>`price_max` (query i64)<br>`top_level_category_id` (query String enum{0, 1, 2, 3})<br>`category_id` (query i64) | `ApiKeyAuth` | `StubhubExploreResponse` |  |
| stubhub | `stubhub.navigation_categories` | `stubhub-navigation-categories` | `GET /stubhub/navigation-categories` | `category_id` (query String enum{1, 2, 3} required) | `ApiKeyAuth` | `StubhubNavigationCategoriesResponse` |  |
| stubhub | `stubhub.performer_events` | `stubhub-performer-events` | `GET /stubhub/performer-events` | `performer_slug` (query String required)<br>`performer_id` (query i64 required) | `ApiKeyAuth` | `StubhubPerformerEventsResponse` |  |
| stubhub | `stubhub.search` | `stubhub-search` | `GET /stubhub/search` | `query` (query String required) | `ApiKeyAuth` | `StubhubSearchResponse` |  |
| stubhub | `stubhub.suggested_searches` | `stubhub-suggested-searches` | `GET /stubhub/suggested-searches` | none | `ApiKeyAuth` | `StubhubSuggestedSearchesResponse` |  |
| stubhub | `stubhub.trending` | `stubhub-trending` | `GET /stubhub/trending` | `top_level_category_id` (query String enum{0, 1, 2, 3}) | `ApiKeyAuth` | `StubhubTrendingResponse` |  |
| stubhub | `stubhub.trending_events` | `stubhub-trending-events` | `GET /stubhub/trending-events` | `top_level_category_id` (query String enum{0, 1, 2, 3})<br>`page` (query i64) | `ApiKeyAuth` | `StubhubTrendingEventsResponse` |  |
| stubhub | `stubhub.venue_events` | `stubhub-venue-events` | `GET /stubhub/venue-events` | `venue_slug` (query String required)<br>`venue_id` (query i64 required) | `ApiKeyAuth` | `StubhubVenueEventsResponse` |  |
