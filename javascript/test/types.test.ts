import { StubHubClient } from "../src/index.js";

const client = new StubHubClient({ apiKey: "test-key" });
void client.carousel({"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1});
void client.request("stubhub-carousel", {"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1});
const streamResponse: Promise<Response> = client.request("stubhub-carousel", {"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("stubhub-carousel", {"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.carousel({"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("stubhub-carousel", {"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1, "max": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("stubhub-carousel", {"performer_slug": "sample", "performer_id": 1, "top_level_category_id": 1, "category_id": 1, "lat": 1, "lon": 1}, { responseType: "text" });
void rawText;


void client.suggestedSearches();
void client.request("stubhub-suggested-searches");
// @ts-expect-error The selected operation requires its documented params.
void client.carousel();
