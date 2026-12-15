package net.crawlora.stubhub;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the StubHub endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 11;
    public static final List<String> OPERATION_IDS = List.of(
            "stubhub-carousel",
            "stubhub-categories",
            "stubhub-category-events",
            "stubhub-explore",
            "stubhub-navigation-categories",
            "stubhub-performer-events",
            "stubhub-search",
            "stubhub-suggested-searches",
            "stubhub-trending",
            "stubhub-trending-events",
            "stubhub-venue-events"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("stubhub-carousel", new Operation("stubhub-carousel", "GET", "/stubhub/carousel", Map.ofEntries(Map.entry("performer_slug", new Param("performer_slug", "query", true, "string", List.of(), "csv")), Map.entry("performer_id", new Param("performer_id", "query", true, "integer", List.of(), "csv")), Map.entry("top_level_category_id", new Param("top_level_category_id", "query", true, "integer", List.of("1", "2", "3"), "csv")), Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv")), Map.entry("max", new Param("max", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-categories", new Operation("stubhub-categories", "GET", "/stubhub/categories", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-category-events", new Operation("stubhub-category-events", "GET", "/stubhub/category-events", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("radius_miles", new Param("radius_miles", "query", false, "integer", List.of(), "csv")), Map.entry("include_parking_passes", new Param("include_parking_passes", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-explore", new Operation("stubhub-explore", "GET", "/stubhub/explore", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "integer", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "integer", List.of(), "csv")), Map.entry("top_level_category_id", new Param("top_level_category_id", "query", false, "integer", List.of("0", "1", "2", "3"), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-navigation-categories", new Operation("stubhub-navigation-categories", "GET", "/stubhub/navigation-categories", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "integer", List.of("1", "2", "3"), "csv"))), List.of("application/json")));
        operations.put("stubhub-performer-events", new Operation("stubhub-performer-events", "GET", "/stubhub/performer-events", Map.ofEntries(Map.entry("performer_slug", new Param("performer_slug", "query", true, "string", List.of(), "csv")), Map.entry("performer_id", new Param("performer_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-search", new Operation("stubhub-search", "GET", "/stubhub/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-suggested-searches", new Operation("stubhub-suggested-searches", "GET", "/stubhub/suggested-searches", Map.of(), List.of("application/json")));
        operations.put("stubhub-trending", new Operation("stubhub-trending", "GET", "/stubhub/trending", Map.ofEntries(Map.entry("top_level_category_id", new Param("top_level_category_id", "query", false, "integer", List.of("0", "1", "2", "3"), "csv"))), List.of("application/json")));
        operations.put("stubhub-trending-events", new Operation("stubhub-trending-events", "GET", "/stubhub/trending-events", Map.ofEntries(Map.entry("top_level_category_id", new Param("top_level_category_id", "query", false, "integer", List.of("0", "1", "2", "3"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("stubhub-venue-events", new Operation("stubhub-venue-events", "GET", "/stubhub/venue-events", Map.ofEntries(Map.entry("venue_slug", new Param("venue_slug", "query", true, "string", List.of(), "csv")), Map.entry("venue_id", new Param("venue_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown StubHub operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object carousel(Map<String, ?> params) { return request("stubhub-carousel", params); }
    public Object categories(Map<String, ?> params) { return request("stubhub-categories", params); }
    public Object categoryEvents(Map<String, ?> params) { return request("stubhub-category-events", params); }
    public Object explore(Map<String, ?> params) { return request("stubhub-explore", params); }
    public Object navigationCategories(Map<String, ?> params) { return request("stubhub-navigation-categories", params); }
    public Object performerEvents(Map<String, ?> params) { return request("stubhub-performer-events", params); }
    public Object search(Map<String, ?> params) { return request("stubhub-search", params); }
    public Object suggestedSearches(Map<String, ?> params) { return request("stubhub-suggested-searches", params); }
    public Object trending(Map<String, ?> params) { return request("stubhub-trending", params); }
    public Object trendingEvents(Map<String, ?> params) { return request("stubhub-trending-events", params); }
    public Object venueEvents(Map<String, ?> params) { return request("stubhub-venue-events", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
