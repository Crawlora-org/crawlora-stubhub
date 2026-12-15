require_relative "lib/crawlora/stubhub/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-stubhub"
  spec.version = Crawlora::Stubhub::VERSION
  spec.summary = "StubHub API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted StubHub API. Access ticketed event search, category browse, trending events, and venue and performer schedules. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stubhub-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-stubhub", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-stubhub/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
