<?php

declare(strict_types=1);

namespace Crawlora\Stubhub;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'stubhub';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["stubhub-carousel", "stubhub-categories", "stubhub-category-events", "stubhub-explore", "stubhub-navigation-categories", "stubhub-performer-events", "stubhub-search", "stubhub-suggested-searches", "stubhub-trending", "stubhub-trending-events", "stubhub-venue-events"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"stubhub-carousel": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-carousel", "method": "GET", "params": [{"description": "StubHub performer URL slug", "in": "query", "name": "performer_slug", "required": true, "type": "string", "x-example": "g-e-m-tickets"}, {"description": "StubHub performer numeric id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 1503169}, {"description": "Top-level category: 1 (Theater), 2 (Sports), or 3 (Concerts)", "enum": [1, 2, 3], "in": "query", "name": "top_level_category_id", "required": true, "type": "integer", "x-example": 1}, {"description": "StubHub category id", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 23022}, {"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 22.364}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": 114.109}, {"default": 10, "description": "Maximum items per carousel section; defaults to 10", "in": "query", "maximum": 50, "minimum": 1, "name": "max", "type": "integer"}], "path": "/stubhub/carousel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_slug", "required": true, "type": "string"}, {"in": "query", "name": "performer_id", "required": true, "type": "integer"}, {"enum": ["1", "2", "3"], "in": "query", "name": "top_level_category_id", "required": true, "type": "integer"}, {"in": "query", "name": "category_id", "required": true, "type": "integer"}, {"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "max", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-categories": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-categories", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 34.0549076}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -118.242643}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}], "path": "/stubhub/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}], "security": ["ApiKeyAuth"]}, "stubhub-category-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-category-events", "method": "GET", "params": [{"description": "A category id from stubhub-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 3}, {"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 40.7127753}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -74.0059728}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}, {"default": 1, "description": "One-based result page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Search radius in miles from lat/lon", "in": "query", "maximum": 500, "minimum": 1, "name": "radius_miles", "type": "integer"}, {"default": false, "description": "Also include parking-pass-only listings alongside regular events", "in": "query", "name": "include_parking_passes", "type": "boolean"}], "path": "/stubhub/category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}, {"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "radius_miles", "type": "integer"}, {"in": "query", "name": "include_parking_passes", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "stubhub-explore": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-explore", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 34.0549076}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -118.242643}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}, {"description": "Minimum ticket price filter", "in": "query", "name": "price_min", "type": "integer"}, {"description": "Maximum ticket price filter", "in": "query", "name": "price_max", "type": "integer"}, {"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"description": "Filter to one category/subcategory id. stubhub-categories discovers ids with a currently-listed event nearby, but only a small subset -- known-good ids: NBA 6453, MLB 6456, NFL 5084, NHL 4871, MLS 5062, Tennis 1012, Golf 1009 (Sports); Pop/Rock 260542, Alternative Music 1059, Classical 1014, R&B 1027, Rap and Hip-Hop Music 1026 (Concerts); Comedy 1015, Musicals 1017, Plays 358959, Family 2294 (Theater); Festival Tickets 1023 (works alone, no top_level_category_id needed)", "in": "query", "name": "category_id", "type": "integer", "x-example": 6453}], "path": "/stubhub/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-navigation-categories": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-navigation-categories", "method": "GET", "params": [{"description": "Top-level category: 1=Theater, 2=Sports, 3=Concerts", "enum": [1, 2, 3], "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 1}], "path": "/stubhub/navigation-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["1", "2", "3"], "in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-performer-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-performer-events", "method": "GET", "params": [{"description": "The performer's URL slug, e.g. kansas-city-chiefs-tickets", "in": "query", "name": "performer_slug", "required": true, "type": "string", "x-example": "kansas-city-chiefs-tickets"}, {"description": "The performer's numeric id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 6063}], "path": "/stubhub/performer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_slug", "required": true, "type": "string"}, {"in": "query", "name": "performer_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-search": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "The Weeknd"}], "path": "/stubhub/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "stubhub-suggested-searches": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-suggested-searches", "method": "GET", "params": [], "path": "/stubhub/suggested-searches", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "stubhub-trending": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-trending", "method": "GET", "params": [{"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}], "path": "/stubhub/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-trending-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-trending-events", "method": "GET", "params": [{"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"default": 1, "description": "One-based result page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/stubhub/trending-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-venue-events", "method": "GET", "params": [{"description": "The venue's URL slug, e.g. geha-field-at-arrowhead-stadium-tickets", "in": "query", "name": "venue_slug", "required": true, "type": "string", "x-example": "geha-field-at-arrowhead-stadium-tickets"}, {"description": "The venue's numeric id", "in": "query", "name": "venue_id", "required": true, "type": "integer", "x-example": 4467}], "path": "/stubhub/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue_slug", "required": true, "type": "string"}, {"in": "query", "name": "venue_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-stubhub-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function carousel(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-carousel", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-categories", $params, $responseType);
    }
    public function category_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-category-events", $params, $responseType);
    }
    public function explore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-explore", $params, $responseType);
    }
    public function navigation_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-navigation-categories", $params, $responseType);
    }
    public function performer_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-performer-events", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-search", $params, $responseType);
    }
    public function suggested_searches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-suggested-searches", $params, $responseType);
    }
    public function trending(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-trending", $params, $responseType);
    }
    public function trending_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-trending-events", $params, $responseType);
    }
    public function venue_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("stubhub-venue-events", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
