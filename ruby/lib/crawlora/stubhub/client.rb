require "json"
require "net/http"
require "uri"

module Crawlora
  module Stubhub
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"stubhub-carousel": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-carousel", "method": "GET", "params": [{"description": "StubHub performer URL slug", "in": "query", "name": "performer_slug", "required": true, "type": "string", "x-example": "g-e-m-tickets"}, {"description": "StubHub performer numeric id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 1503169}, {"description": "Top-level category: 1 (Theater), 2 (Sports), or 3 (Concerts)", "enum": [1, 2, 3], "in": "query", "name": "top_level_category_id", "required": true, "type": "integer", "x-example": 1}, {"description": "StubHub category id", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 23022}, {"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 22.364}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": 114.109}, {"default": 10, "description": "Maximum items per carousel section; defaults to 10", "in": "query", "maximum": 50, "minimum": 1, "name": "max", "type": "integer"}], "path": "/stubhub/carousel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_slug", "required": true, "type": "string"}, {"in": "query", "name": "performer_id", "required": true, "type": "integer"}, {"enum": ["1", "2", "3"], "in": "query", "name": "top_level_category_id", "required": true, "type": "integer"}, {"in": "query", "name": "category_id", "required": true, "type": "integer"}, {"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "max", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-categories": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-categories", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 34.0549076}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -118.242643}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}], "path": "/stubhub/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}], "security": ["ApiKeyAuth"]}, "stubhub-category-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-category-events", "method": "GET", "params": [{"description": "A category id from stubhub-categories", "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 3}, {"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 40.7127753}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -74.0059728}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}, {"default": 1, "description": "One-based result page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Search radius in miles from lat/lon", "in": "query", "maximum": 500, "minimum": 1, "name": "radius_miles", "type": "integer"}, {"default": false, "description": "Also include parking-pass-only listings alongside regular events", "in": "query", "name": "include_parking_passes", "type": "boolean"}], "path": "/stubhub/category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "integer"}, {"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "radius_miles", "type": "integer"}, {"in": "query", "name": "include_parking_passes", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "stubhub-explore": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-explore", "method": "GET", "params": [{"description": "Latitude, -90 to 90", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 34.0549076}, {"description": "Longitude, -180 to 180", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -118.242643}, {"description": "Start of the date range: RFC3339 or a bare date (e.g. 2026-09-15). Defaults to now.", "in": "query", "name": "from", "type": "string", "x-example": "2026-09-15"}, {"description": "End of the date range, same accepted formats as from. Defaults to 14 days after from.", "in": "query", "name": "to", "type": "string", "x-example": "2026-09-29"}, {"description": "Minimum ticket price filter", "in": "query", "name": "price_min", "type": "integer"}, {"description": "Maximum ticket price filter", "in": "query", "name": "price_max", "type": "integer"}, {"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"description": "Filter to one category/subcategory id. stubhub-categories discovers ids with a currently-listed event nearby, but only a small subset -- known-good ids: NBA 6453, MLB 6456, NFL 5084, NHL 4871, MLS 5062, Tennis 1012, Golf 1009 (Sports); Pop/Rock 260542, Alternative Music 1059, Classical 1014, R&B 1027, Rap and Hip-Hop Music 1026 (Concerts); Comedy 1015, Musicals 1017, Plays 358959, Family 2294 (Theater); Festival Tickets 1023 (works alone, no top_level_category_id needed)", "in": "query", "name": "category_id", "type": "integer", "x-example": 6453}], "path": "/stubhub/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-navigation-categories": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-navigation-categories", "method": "GET", "params": [{"description": "Top-level category: 1=Theater, 2=Sports, 3=Concerts", "enum": [1, 2, 3], "in": "query", "name": "category_id", "required": true, "type": "integer", "x-example": 1}], "path": "/stubhub/navigation-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["1", "2", "3"], "in": "query", "name": "category_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-performer-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-performer-events", "method": "GET", "params": [{"description": "The performer's URL slug, e.g. kansas-city-chiefs-tickets", "in": "query", "name": "performer_slug", "required": true, "type": "string", "x-example": "kansas-city-chiefs-tickets"}, {"description": "The performer's numeric id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 6063}], "path": "/stubhub/performer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_slug", "required": true, "type": "string"}, {"in": "query", "name": "performer_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-search": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "The Weeknd"}], "path": "/stubhub/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "stubhub-suggested-searches": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-suggested-searches", "method": "GET", "params": [], "path": "/stubhub/suggested-searches", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "stubhub-trending": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-trending", "method": "GET", "params": [{"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}], "path": "/stubhub/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-trending-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-trending-events", "method": "GET", "params": [{"default": 0, "description": "Filter to one top-level vertical", "enum": [0, 1, 2, 3], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"default": 1, "description": "One-based result page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/stubhub/trending-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["0", "1", "2", "3"], "in": "query", "name": "top_level_category_id", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stubhub-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "stubhub-venue-events", "method": "GET", "params": [{"description": "The venue's URL slug, e.g. geha-field-at-arrowhead-stadium-tickets", "in": "query", "name": "venue_slug", "required": true, "type": "string", "x-example": "geha-field-at-arrowhead-stadium-tickets"}, {"description": "The venue's numeric id", "in": "query", "name": "venue_id", "required": true, "type": "integer", "x-example": 4467}], "path": "/stubhub/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue_slug", "required": true, "type": "string"}, {"in": "query", "name": "venue_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["stubhub-carousel", "stubhub-categories", "stubhub-category-events", "stubhub-explore", "stubhub-navigation-categories", "stubhub-performer-events", "stubhub-search", "stubhub-suggested-searches", "stubhub-trending", "stubhub-trending-events", "stubhub-venue-events"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-stubhub-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('carousel') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-carousel', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-categories', params, response_type: response_type)
      end
      define_method('category_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-category-events', params, response_type: response_type)
      end
      define_method('explore') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-explore', params, response_type: response_type)
      end
      define_method('navigation_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-navigation-categories', params, response_type: response_type)
      end
      define_method('performer_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-performer-events', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-search', params, response_type: response_type)
      end
      define_method('suggested_searches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-suggested-searches', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-trending', params, response_type: response_type)
      end
      define_method('trending_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-trending-events', params, response_type: response_type)
      end
      define_method('venue_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stubhub-venue-events', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
