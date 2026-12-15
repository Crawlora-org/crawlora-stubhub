use crawlora_stubhub::{Client, ModelStubhubSearchResponseDoc, StubhubSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .stubhub
        .search(StubhubSearchParams {
            query: Some("basketball".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelStubhubSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
