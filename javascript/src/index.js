import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class StubHubClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-stubhub-js/0.1.0" });
    this["carousel"] = (...args) => this.request("stubhub-carousel", ...args);
    this["categories"] = (...args) => this.request("stubhub-categories", ...args);
    this["categoryEvents"] = (...args) => this.request("stubhub-category-events", ...args);
    this["explore"] = (...args) => this.request("stubhub-explore", ...args);
    this["navigationCategories"] = (...args) => this.request("stubhub-navigation-categories", ...args);
    this["performerEvents"] = (...args) => this.request("stubhub-performer-events", ...args);
    this["search"] = (...args) => this.request("stubhub-search", ...args);
    this["suggestedSearches"] = (...args) => this.request("stubhub-suggested-searches", ...args);
    this["trending"] = (...args) => this.request("stubhub-trending", ...args);
    this["trendingEvents"] = (...args) => this.request("stubhub-trending-events", ...args);
    this["venueEvents"] = (...args) => this.request("stubhub-venue-events", ...args);
  }
}

export { StubHubClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default StubHubClient;
