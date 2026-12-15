# Crawlora StubHub JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stubhub | `stubhub.carousel` | `stubhub-carousel` | `GET /stubhub/carousel` | `performer_slug` (query string required)<br>`performer_id` (query number required)<br>`top_level_category_id` (query 1 \| 2 \| 3 required)<br>`category_id` (query number required)<br>`lat` (query number required)<br>`lon` (query number required)<br>`max` (query number) | `ApiKeyAuth` | `StubhubCarouselResponse` |  |
| stubhub | `stubhub.categories` | `stubhub-categories` | `GET /stubhub/categories` | `lat` (query number required)<br>`lon` (query number required)<br>`from` (query string)<br>`to` (query string) | `ApiKeyAuth` | `StubhubCategoriesResponse` |  |
| stubhub | `stubhub.categoryEvents` | `stubhub-category-events` | `GET /stubhub/category-events` | `category_id` (query number required)<br>`lat` (query number required)<br>`lon` (query number required)<br>`from` (query string)<br>`to` (query string)<br>`page` (query number)<br>`radius_miles` (query number)<br>`include_parking_passes` (query boolean) | `ApiKeyAuth` | `StubhubCategoryEventsResponse` |  |
| stubhub | `stubhub.explore` | `stubhub-explore` | `GET /stubhub/explore` | `lat` (query number required)<br>`lon` (query number required)<br>`from` (query string)<br>`to` (query string)<br>`price_min` (query number)<br>`price_max` (query number)<br>`top_level_category_id` (query 0 \| 1 \| 2 \| 3)<br>`category_id` (query number) | `ApiKeyAuth` | `StubhubExploreResponse` |  |
| stubhub | `stubhub.navigationCategories` | `stubhub-navigation-categories` | `GET /stubhub/navigation-categories` | `category_id` (query 1 \| 2 \| 3 required) | `ApiKeyAuth` | `StubhubNavigationCategoriesResponse` |  |
| stubhub | `stubhub.performerEvents` | `stubhub-performer-events` | `GET /stubhub/performer-events` | `performer_slug` (query string required)<br>`performer_id` (query number required) | `ApiKeyAuth` | `StubhubPerformerEventsResponse` |  |
| stubhub | `stubhub.search` | `stubhub-search` | `GET /stubhub/search` | `query` (query string required) | `ApiKeyAuth` | `StubhubSearchResponse` |  |
| stubhub | `stubhub.suggestedSearches` | `stubhub-suggested-searches` | `GET /stubhub/suggested-searches` | none | `ApiKeyAuth` | `StubhubSuggestedSearchesResponse` |  |
| stubhub | `stubhub.trending` | `stubhub-trending` | `GET /stubhub/trending` | `top_level_category_id` (query 0 \| 1 \| 2 \| 3) | `ApiKeyAuth` | `StubhubTrendingResponse` |  |
| stubhub | `stubhub.trendingEvents` | `stubhub-trending-events` | `GET /stubhub/trending-events` | `top_level_category_id` (query 0 \| 1 \| 2 \| 3)<br>`page` (query number) | `ApiKeyAuth` | `StubhubTrendingEventsResponse` |  |
| stubhub | `stubhub.venueEvents` | `stubhub-venue-events` | `GET /stubhub/venue-events` | `venue_slug` (query string required)<br>`venue_id` (query number required) | `ApiKeyAuth` | `StubhubVenueEventsResponse` |  |
