import { StubHubClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new StubHubClient({ apiKey });

  const search = await client.search({ query: "basketball" });
  console.log("search", search);
  const suggestedSearches = await client.suggestedSearches({  });
  console.log("suggestedSearches", suggestedSearches);
