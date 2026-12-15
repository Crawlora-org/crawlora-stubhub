from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelStubhubVenueEventsResponseDoc = TypedDict('ModelStubhubVenueEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubVenueEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubVenueEventsResponse = TypedDict('ModelStubhubVenueEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelStubhubVenueEvent]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'venue_id': NotRequired[int],
    'venue_slug': NotRequired[str],
}, total=False)

ModelStubhubVenueEvent = TypedDict('ModelStubhubVenueEvent', {
    'availability': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'low_price': NotRequired[float],
    'name': NotRequired[str],
    'price_currency': NotRequired[str],
    'start_date': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelStubhubTrendingEventsResponseDoc = TypedDict('ModelStubhubTrendingEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubTrendingEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubTrendingEventsResponse = TypedDict('ModelStubhubTrendingEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelStubhubTrendingEvent]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
    'top_level_category_id': NotRequired[int],
    'total_count': NotRequired[int],
}, total=False)

ModelStubhubTrendingEvent = TypedDict('ModelStubhubTrendingEvent', {
    'category_id': NotRequired[int],
    'date': NotRequired[str],
    'day_of_week': NotRequired[str],
    'event_id': NotRequired[int],
    'image_url': NotRequired[str],
    'is_date_confirmed': NotRequired[bool],
    'is_time_confirmed': NotRequired[bool],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'time': NotRequired[str],
    'url': NotRequired[str],
    'venue_name': NotRequired[str],
}, total=False)

ModelStubhubTrendingResponseDoc = TypedDict('ModelStubhubTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubTrendingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubTrendingResponse = TypedDict('ModelStubhubTrendingResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'performers': NotRequired[list[ModelStubhubTrendingPerformer]],
    'source_url': NotRequired[str],
    'top_level_category_id': NotRequired[int],
}, total=False)

ModelStubhubTrendingPerformer = TypedDict('ModelStubhubTrendingPerformer', {
    'event_dates_range': NotRequired[str],
    'favorites_count': NotRequired[int],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelStubhubSuggestedSearchesResponseDoc = TypedDict('ModelStubhubSuggestedSearchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubSuggestedSearchesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubSuggestedSearchesResponse = TypedDict('ModelStubhubSuggestedSearchesResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelStubhubSuggestedSearch]],
}, total=False)

ModelStubhubSuggestedSearch = TypedDict('ModelStubhubSuggestedSearch', {
    'category_image_url': NotRequired[str],
    'id': NotRequired[int],
    'title': NotRequired[str],
    'top_level_category_id': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelStubhubSearchResponseDoc = TypedDict('ModelStubhubSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubSearchResponse = TypedDict('ModelStubhubSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelStubhubSearchGroup]],
    'more': NotRequired[bool],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'special_char_only': NotRequired[bool],
}, total=False)

ModelStubhubSearchGroup = TypedDict('ModelStubhubSearchGroup', {
    'count': NotRequired[int],
    'entity': NotRequired[int],
    'results': NotRequired[list[ModelStubhubSearchResult]],
}, total=False)

ModelStubhubSearchResult = TypedDict('ModelStubhubSearchResult', {
    'category_image_url': NotRequired[str],
    'entity_type': NotRequired[int],
    'icon_name': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelStubhubPerformerEventsResponseDoc = TypedDict('ModelStubhubPerformerEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubPerformerEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubPerformerEventsResponse = TypedDict('ModelStubhubPerformerEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelStubhubPerformerEvent]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'performer_id': NotRequired[int],
    'performer_slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelStubhubPerformerEvent = TypedDict('ModelStubhubPerformerEvent', {
    'availability': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'low_price': NotRequired[float],
    'name': NotRequired[str],
    'price_currency': NotRequired[str],
    'start_date': NotRequired[str],
    'url': NotRequired[str],
    'venue_city': NotRequired[str],
    'venue_country': NotRequired[str],
    'venue_name': NotRequired[str],
    'venue_state': NotRequired[str],
}, total=False)

ModelStubhubNavigationCategoriesResponseDoc = TypedDict('ModelStubhubNavigationCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubNavigationCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubNavigationCategoriesResponse = TypedDict('ModelStubhubNavigationCategoriesResponse', {
    'category_id': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'subcategories': NotRequired[list[ModelStubhubNavigationCategory]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'view_all_content': NotRequired[str],
}, total=False)

ModelStubhubNavigationCategory = TypedDict('ModelStubhubNavigationCategory', {
    'id': NotRequired[int],
    'subcategories': NotRequired[list[ModelStubhubNavigationCategory]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'view_all_content': NotRequired[str],
}, total=False)

ModelStubhubExploreResponseDoc = TypedDict('ModelStubhubExploreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubExploreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubExploreResponse = TypedDict('ModelStubhubExploreResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelStubhubExploreEvent]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'from': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'source_url': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

ModelStubhubExploreEvent = TypedDict('ModelStubhubExploreEvent', {
    'category_id': NotRequired[int],
    'date': NotRequired[str],
    'day_of_week': NotRequired[str],
    'event_id': NotRequired[int],
    'has_active_listings': NotRequired[bool],
    'image_url': NotRequired[str],
    'is_date_confirmed': NotRequired[bool],
    'is_time_confirmed': NotRequired[bool],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'time': NotRequired[str],
    'url': NotRequired[str],
    'venue_name': NotRequired[str],
}, total=False)

ModelStubhubCategoryEventsResponseDoc = TypedDict('ModelStubhubCategoryEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubCategoryEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubCategoryEventsResponse = TypedDict('ModelStubhubCategoryEventsResponse', {
    'category_id': NotRequired[int],
    'count': NotRequired[int],
    'events': NotRequired[list[ModelStubhubCategoryEvent]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelStubhubCategoryEvent = TypedDict('ModelStubhubCategoryEvent', {
    'country': NotRequired[str],
    'date': NotRequired[str],
    'day_of_week': NotRequired[str],
    'distance_miles': NotRequired[str],
    'event_id': NotRequired[int],
    'has_active_listings': NotRequired[bool],
    'is_date_confirmed': NotRequired[bool],
    'is_multiday_event': NotRequired[bool],
    'is_parking_pass': NotRequired[bool],
    'is_time_confirmed': NotRequired[bool],
    'name': NotRequired[str],
    'time': NotRequired[str],
    'url': NotRequired[str],
    'venue_city': NotRequired[str],
    'venue_name': NotRequired[str],
    'venue_state': NotRequired[str],
}, total=False)

ModelStubhubCategoriesResponseDoc = TypedDict('ModelStubhubCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubCategoriesResponse = TypedDict('ModelStubhubCategoriesResponse', {
    'categories': NotRequired[list[ModelStubhubCategory]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'from': NotRequired[str],
    'source_url': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

ModelStubhubCategory = TypedDict('ModelStubhubCategory', {
    'id': NotRequired[int],
    'is_venue': NotRequired[bool],
    'min_price': NotRequired[float],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelStubhubCarouselResponseDoc = TypedDict('ModelStubhubCarouselResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStubhubCarouselResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStubhubCarouselResponse = TypedDict('ModelStubhubCarouselResponse', {
    'alternative_performers': NotRequired[list[ModelStubhubCarouselPerson]],
    'category_id': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'max': NotRequired[int],
    'maybe_interested_in': NotRequired[list[ModelStubhubCarouselPerson]],
    'performer_id': NotRequired[int],
    'performer_slug': NotRequired[str],
    'recently_viewed': NotRequired[list[ModelStubhubCarouselPerson]],
    'source_url': NotRequired[str],
    'top_level_category_id': NotRequired[int],
    'trending_events': NotRequired[list[ModelStubhubCarouselEvent]],
}, total=False)

ModelStubhubCarouselEvent = TypedDict('ModelStubhubCarouselEvent', {
    'category_id': NotRequired[int],
    'day_of_week': NotRequired[str],
    'event_id': NotRequired[int],
    'image_url': NotRequired[str],
    'is_date_confirmed': NotRequired[bool],
    'is_time_confirmed': NotRequired[bool],
    'local_event_date': NotRequired[str],
    'local_event_time': NotRequired[str],
    'location': NotRequired[str],
    'min_price': NotRequired[float],
    'name': NotRequired[str],
    'url': NotRequired[str],
    'venue_name': NotRequired[str],
}, total=False)

ModelStubhubCarouselPerson = TypedDict('ModelStubhubCarouselPerson', {
    'available_local_events': NotRequired[int],
    'category_id': NotRequired[int],
    'formatted_local_events_dates': NotRequired[str],
    'image_credit_name': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

StubhubCarouselResponse = ModelStubhubCarouselResponseDoc
StubhubCarouselParams = TypedDict('StubhubCarouselParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
    'top_level_category_id': Required[Literal[1, 2, 3]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'max': NotRequired[int],
}, total=False)

StubhubCategoriesResponse = ModelStubhubCategoriesResponseDoc
StubhubCategoriesParams = TypedDict('StubhubCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

StubhubCategoryEventsResponse = ModelStubhubCategoryEventsResponseDoc
StubhubCategoryEventsParams = TypedDict('StubhubCategoryEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
    'radius_miles': NotRequired[int],
    'include_parking_passes': NotRequired[bool],
}, total=False)

StubhubExploreResponse = ModelStubhubExploreResponseDoc
StubhubExploreParams = TypedDict('StubhubExploreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'category_id': NotRequired[int],
}, total=False)

StubhubNavigationCategoriesResponse = ModelStubhubNavigationCategoriesResponseDoc
StubhubNavigationCategoriesParams = TypedDict('StubhubNavigationCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[Literal[1, 2, 3]],
}, total=False)

StubhubPerformerEventsResponse = ModelStubhubPerformerEventsResponseDoc
StubhubPerformerEventsParams = TypedDict('StubhubPerformerEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
}, total=False)

StubhubSearchResponse = ModelStubhubSearchResponseDoc
StubhubSearchParams = TypedDict('StubhubSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

StubhubSuggestedSearchesResponse = ModelStubhubSuggestedSearchesResponseDoc
StubhubSuggestedSearchesParams = TypedDict('StubhubSuggestedSearchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

StubhubTrendingResponse = ModelStubhubTrendingResponseDoc
StubhubTrendingParams = TypedDict('StubhubTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
}, total=False)

StubhubTrendingEventsResponse = ModelStubhubTrendingEventsResponseDoc
StubhubTrendingEventsParams = TypedDict('StubhubTrendingEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'page': NotRequired[int],
}, total=False)

StubhubVenueEventsResponse = ModelStubhubVenueEventsResponseDoc
StubhubVenueEventsParams = TypedDict('StubhubVenueEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'venue_slug': Required[str],
    'venue_id': Required[int],
}, total=False)

class StubhubGroup:
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselStreamParams]) -> BinaryIO: ...
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselTextResponseParams]) -> str: ...
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselDefaultParams]) -> StubhubCarouselResponse: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesDefaultParams]) -> StubhubCategoriesResponse: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsDefaultParams]) -> StubhubCategoryEventsResponse: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreDefaultParams]) -> StubhubExploreResponse: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesTextResponseParams]) -> str: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesDefaultParams]) -> StubhubNavigationCategoriesResponse: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsTextResponseParams]) -> str: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsDefaultParams]) -> StubhubPerformerEventsResponse: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchDefaultParams]) -> StubhubSearchResponse: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesStreamParams]) -> BinaryIO: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesTextResponseParams]) -> str: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesDefaultParams]) -> StubhubSuggestedSearchesResponse: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingDefaultParams]) -> StubhubTrendingResponse: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsTextResponseParams]) -> str: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsDefaultParams]) -> StubhubTrendingEventsResponse: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsDefaultParams]) -> StubhubVenueEventsResponse: ...

OperationId = Literal[
    'stubhub-carousel',
    'stubhub-categories',
    'stubhub-category-events',
    'stubhub-explore',
    'stubhub-navigation-categories',
    'stubhub-performer-events',
    'stubhub-search',
    'stubhub-suggested-searches',
    'stubhub-trending',
    'stubhub-trending-events',
    'stubhub-venue-events',
]

class CrawloraClient:
    stubhub: StubhubGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-carousel'],
        params: StubhubCarouselParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCarouselResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-categories'],
        params: StubhubCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-category-events'],
        params: StubhubCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCategoryEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-explore'],
        params: StubhubExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubExploreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-navigation-categories'],
        params: StubhubNavigationCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubNavigationCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-performer-events'],
        params: StubhubPerformerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubPerformerEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-search'],
        params: StubhubSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-suggested-searches'],
        params: StubhubSuggestedSearchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubSuggestedSearchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-trending'],
        params: StubhubTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-trending-events'],
        params: StubhubTrendingEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubTrendingEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stubhub-venue-events'],
        params: StubhubVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubVenueEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-carousel'],
        params: StubhubCarouselParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCarouselResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-categories'],
        params: StubhubCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-category-events'],
        params: StubhubCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubCategoryEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-explore'],
        params: StubhubExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubExploreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-navigation-categories'],
        params: StubhubNavigationCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubNavigationCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-performer-events'],
        params: StubhubPerformerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubPerformerEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-search'],
        params: StubhubSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-suggested-searches'],
        params: StubhubSuggestedSearchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubSuggestedSearchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-trending'],
        params: StubhubTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-trending-events'],
        params: StubhubTrendingEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubTrendingEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stubhub-venue-events'],
        params: StubhubVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StubhubVenueEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class StubHubClient(CrawloraClient):
    def __enter__(self) -> StubHubClient: ...
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselStreamParams]) -> BinaryIO: ...
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselTextResponseParams]) -> str: ...
    @overload
    def carousel(self, **params: Unpack[StubhubCarouselDefaultParams]) -> StubhubCarouselResponse: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[StubhubCategoriesDefaultParams]) -> StubhubCategoriesResponse: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def category_events(self, **params: Unpack[StubhubCategoryEventsDefaultParams]) -> StubhubCategoryEventsResponse: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[StubhubExploreDefaultParams]) -> StubhubExploreResponse: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesTextResponseParams]) -> str: ...
    @overload
    def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesDefaultParams]) -> StubhubNavigationCategoriesResponse: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsTextResponseParams]) -> str: ...
    @overload
    def performer_events(self, **params: Unpack[StubhubPerformerEventsDefaultParams]) -> StubhubPerformerEventsResponse: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[StubhubSearchDefaultParams]) -> StubhubSearchResponse: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesStreamParams]) -> BinaryIO: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesTextResponseParams]) -> str: ...
    @overload
    def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesDefaultParams]) -> StubhubSuggestedSearchesResponse: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[StubhubTrendingDefaultParams]) -> StubhubTrendingResponse: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsTextResponseParams]) -> str: ...
    @overload
    def trending_events(self, **params: Unpack[StubhubTrendingEventsDefaultParams]) -> StubhubTrendingEventsResponse: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[StubhubVenueEventsDefaultParams]) -> StubhubVenueEventsResponse: ...

class AsyncStubHubClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncStubHubClient: ...
    stubhub: _AsyncStubhubGroup
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselStreamParams]) -> BinaryIO: ...
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselTextResponseParams]) -> str: ...
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselDefaultParams]) -> StubhubCarouselResponse: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesDefaultParams]) -> StubhubCategoriesResponse: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsDefaultParams]) -> StubhubCategoryEventsResponse: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreDefaultParams]) -> StubhubExploreResponse: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesTextResponseParams]) -> str: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesDefaultParams]) -> StubhubNavigationCategoriesResponse: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsTextResponseParams]) -> str: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsDefaultParams]) -> StubhubPerformerEventsResponse: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchDefaultParams]) -> StubhubSearchResponse: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesStreamParams]) -> BinaryIO: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesTextResponseParams]) -> str: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesDefaultParams]) -> StubhubSuggestedSearchesResponse: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingDefaultParams]) -> StubhubTrendingResponse: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsTextResponseParams]) -> str: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsDefaultParams]) -> StubhubTrendingEventsResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsDefaultParams]) -> StubhubVenueEventsResponse: ...

class _AsyncStubhubGroup:
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselStreamParams]) -> BinaryIO: ...
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselTextResponseParams]) -> str: ...
    @overload
    async def carousel(self, **params: Unpack[StubhubCarouselDefaultParams]) -> StubhubCarouselResponse: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[StubhubCategoriesDefaultParams]) -> StubhubCategoriesResponse: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def category_events(self, **params: Unpack[StubhubCategoryEventsDefaultParams]) -> StubhubCategoryEventsResponse: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[StubhubExploreDefaultParams]) -> StubhubExploreResponse: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesTextResponseParams]) -> str: ...
    @overload
    async def navigation_categories(self, **params: Unpack[StubhubNavigationCategoriesDefaultParams]) -> StubhubNavigationCategoriesResponse: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsTextResponseParams]) -> str: ...
    @overload
    async def performer_events(self, **params: Unpack[StubhubPerformerEventsDefaultParams]) -> StubhubPerformerEventsResponse: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[StubhubSearchDefaultParams]) -> StubhubSearchResponse: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesStreamParams]) -> BinaryIO: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesTextResponseParams]) -> str: ...
    @overload
    async def suggested_searches(self, **params: Unpack[StubhubSuggestedSearchesDefaultParams]) -> StubhubSuggestedSearchesResponse: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[StubhubTrendingDefaultParams]) -> StubhubTrendingResponse: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsTextResponseParams]) -> str: ...
    @overload
    async def trending_events(self, **params: Unpack[StubhubTrendingEventsDefaultParams]) -> StubhubTrendingEventsResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[StubhubVenueEventsDefaultParams]) -> StubhubVenueEventsResponse: ...

StubhubCarouselDefaultParams = TypedDict('StubhubCarouselDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
    'top_level_category_id': Required[Literal[1, 2, 3]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'max': NotRequired[int],
}, total=False)

StubhubCarouselTextResponseParams = TypedDict('StubhubCarouselTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
    'top_level_category_id': Required[Literal[1, 2, 3]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'max': NotRequired[int],
}, total=False)

StubhubCarouselStreamParams = TypedDict('StubhubCarouselStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
    'top_level_category_id': Required[Literal[1, 2, 3]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'max': NotRequired[int],
}, total=False)

StubhubCategoriesDefaultParams = TypedDict('StubhubCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

StubhubCategoriesTextResponseParams = TypedDict('StubhubCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

StubhubCategoriesStreamParams = TypedDict('StubhubCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

StubhubCategoryEventsDefaultParams = TypedDict('StubhubCategoryEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
    'radius_miles': NotRequired[int],
    'include_parking_passes': NotRequired[bool],
}, total=False)

StubhubCategoryEventsTextResponseParams = TypedDict('StubhubCategoryEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
    'radius_miles': NotRequired[int],
    'include_parking_passes': NotRequired[bool],
}, total=False)

StubhubCategoryEventsStreamParams = TypedDict('StubhubCategoryEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[int],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
    'radius_miles': NotRequired[int],
    'include_parking_passes': NotRequired[bool],
}, total=False)

StubhubExploreDefaultParams = TypedDict('StubhubExploreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'category_id': NotRequired[int],
}, total=False)

StubhubExploreTextResponseParams = TypedDict('StubhubExploreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'category_id': NotRequired[int],
}, total=False)

StubhubExploreStreamParams = TypedDict('StubhubExploreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'category_id': NotRequired[int],
}, total=False)

StubhubNavigationCategoriesDefaultParams = TypedDict('StubhubNavigationCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[Literal[1, 2, 3]],
}, total=False)

StubhubNavigationCategoriesTextResponseParams = TypedDict('StubhubNavigationCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[Literal[1, 2, 3]],
}, total=False)

StubhubNavigationCategoriesStreamParams = TypedDict('StubhubNavigationCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[Literal[1, 2, 3]],
}, total=False)

StubhubPerformerEventsDefaultParams = TypedDict('StubhubPerformerEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
}, total=False)

StubhubPerformerEventsTextResponseParams = TypedDict('StubhubPerformerEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
}, total=False)

StubhubPerformerEventsStreamParams = TypedDict('StubhubPerformerEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'performer_slug': Required[str],
    'performer_id': Required[int],
}, total=False)

StubhubSearchDefaultParams = TypedDict('StubhubSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

StubhubSearchTextResponseParams = TypedDict('StubhubSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

StubhubSearchStreamParams = TypedDict('StubhubSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

StubhubSuggestedSearchesDefaultParams = TypedDict('StubhubSuggestedSearchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

StubhubSuggestedSearchesTextResponseParams = TypedDict('StubhubSuggestedSearchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

StubhubSuggestedSearchesStreamParams = TypedDict('StubhubSuggestedSearchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

StubhubTrendingDefaultParams = TypedDict('StubhubTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
}, total=False)

StubhubTrendingTextResponseParams = TypedDict('StubhubTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
}, total=False)

StubhubTrendingStreamParams = TypedDict('StubhubTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
}, total=False)

StubhubTrendingEventsDefaultParams = TypedDict('StubhubTrendingEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'page': NotRequired[int],
}, total=False)

StubhubTrendingEventsTextResponseParams = TypedDict('StubhubTrendingEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'page': NotRequired[int],
}, total=False)

StubhubTrendingEventsStreamParams = TypedDict('StubhubTrendingEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'top_level_category_id': NotRequired[Literal[0, 1, 2, 3]],
    'page': NotRequired[int],
}, total=False)

StubhubVenueEventsDefaultParams = TypedDict('StubhubVenueEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'venue_slug': Required[str],
    'venue_id': Required[int],
}, total=False)

StubhubVenueEventsTextResponseParams = TypedDict('StubhubVenueEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'venue_slug': Required[str],
    'venue_id': Required[int],
}, total=False)

StubhubVenueEventsStreamParams = TypedDict('StubhubVenueEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'venue_slug': Required[str],
    'venue_id': Required[int],
}, total=False)
