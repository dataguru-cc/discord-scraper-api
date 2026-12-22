# Discord Scraper API

Scrape Discord with a JSON API. This repo has working Python examples for DataGuru's Discord scraper APIs: Discord Server Details and Discord Server Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Discord APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Discord Server Details](#discord-server-details) | Scrape Discord server metadata, member counts, online users, description, and invite info. | $0.0022 | [https://dataguru.cc/apis/discord-server/](https://dataguru.cc/apis/discord-server/) |
| [Discord Server Search](#discord-server-search) | Search public Discord servers and communities by keyword. | $0.0012 | [https://dataguru.cc/apis/discord-search/](https://dataguru.cc/apis/discord-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/discord-scraper-api.git
cd discord-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py discord-server
```

## Examples

Every example covers all 2 Discord APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O discord.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Discord Server Details

Scrape Discord server metadata, member counts, online users, description, and invite info.

- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/server`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/discord-server/
- Documentation: https://dataguru.cc/documentation/discord-server/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Discord server invite code, invite URL, or server vanity URL (e.g. midjourney) |

**Response fields:** `server_id`, `name`, `profile_url`, `invite_url`, `about`, `about_highlights`, `social_links`, `code_or_slug`, `icon_url`, `banner_url`, `splash_url`, `approximate_member_count`, `approximate_presence_count`, `scraped_at`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/server" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "midjourney"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "server_id": "662267976984297473",
  "name": "Midjourney",
  "profile_url": "https://discord.com/servers/midjourney-662267976984297473",
  "invite_url": "https://discord.gg/midjourney",
  "about": "Midjourney is a new emerging text-to-image AI that brings your imagination into reality. Simply submit a text prompt and the bot will generate a beautiful piece of art in under 60 seconds. \n\nThis community is ready and eager to help you with anything Midjourney related. Explore our resource channels, prompt-crafting forum and support channels, where our team of guides is ready to help you around…",
  "about_highlights": [
    "🤖 Try out the official Midjourney text-to-image AI",
    "👥 Weekly office hours with newest updates and the future",
    "🎨 Chat with other creators about their real-life projects",
    "🔍 Ask questions and explore prompting tips"
  ],
  "social_links": [],
  "code_or_slug": "midjourney",
  "icon_url": "https://cdn.discordapp.com/icons/662267976984297473/39128f6c9fc33f4c95a27d4c601ad7db.png",
  "banner_url": "https://cdn.discordapp.com/banners/662267976984297473/63249e6867f276efc07d32793b7b3b5a.png",
  "splash_url": "https://cdn.discordapp.com/discovery-splashes/662267976984297473/4798759e115d2500fef16347d578729a.jpg?size=512&format=auto",
  "approximate_member_count": 18070421,
  "approximate_presence_count": 509359,
  "scraped_at": "2026-12-15T13:05:32.846384+00:00",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Discord Server Search

Search public Discord servers and communities by keyword.

- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/discord-search/
- Documentation: https://dataguru.cc/documentation/discord-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Max number of servers to return Default: `25`. |
| `query` | string | yes | Search term or community keyword, e.g. gaming |

**Response fields:** `query`, `category`, `search_url`, `total_results`, `scraped_at`, `servers`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "gaming"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "gaming",
  "category": "gaming",
  "search_url": "https://discord.com/servers/gaming",
  "total_results": 12,
  "scraped_at": "2026-12-15T13:05:34.142106+00:00",
  "servers": [
    {
      "rank": 1,
      "server_id": "1193841000108531764",
      "name": "Marvel Rivals",
      "profile_url": "https://discord.com/servers/marvel-rivals-1193841000108531764",
      "invite_url": "https://discord.gg/marvel-rivals-1193841000108531764",
      "about": "Hey Rivals, join us for all the latest news, updates, and cool events happening in Marvel Rivals! \n\nOur server is a chill space to connect with fellow players, share strategies, and have fun together. Whether you’re a hardcore fan or just a casual one, there’s something for all of you here. Dive in and make friends!",
      "about_highlights": [
        "📣 Be the first to know about game updates and patch notes",
        "🎁 Win huge prizes from regular events",
        "💪 Find friends to play with in our LFG channels",
        "⚡ Give feedback to the Marvel Rivals team"
      ],
      "approximate_online": 660217,
      "approximate_members": 4613637,
      "icon_url": "https://cdn.discordapp.com/icons/1193841000108531764/807325567b1a89e4e6b14d2e33fa36e1.png?size=256&format=auto"
    },
    {
      "rank": 3,
      "server_id": "322850917248663552",
      "name": "Official Fortnite",
      "profile_url": "https://discord.com/servers/official-fortnite-322850917248663552",
      "invite_url": "https://discord.gg/official-fortnite-322850917248663552",
      "about": "Jump on the Battle Bus and join the biggest Fortnite party on Discord, hosted by Epic Games!\n\nDrop a follow for news on the latest game updates, collaborations, season launches, and more - if it's in Fortnite, it's in here!\n\nWe have dedicated channels for Battle Royale and Zero Build LFG, tips & tricks for Save The World commanders, forums highlighting amazing community art, and chat channels to…",
      "about_highlights": [
        "📣 The #1 source of Fortnite info on Discord straight from Epic Games!",
        "🎮 Chat about everything Battle Royale, Zero Build, Reload, Save The World, Creative & UEFN, and more!",
        "🎨 Share your top clips, Fortography screenshots, concept art, and highlights with the Fortnite fam!",
        "👋 Need help? We got community support forums and LFG channels to get you back in the game"
      ],
      "approximate_online": 246246,
      "approximate_members": 2443504,
      "icon_url": "https://cdn.discordapp.com/icons/322850917248663552/505d66e17618e09340fcb5c5a6f4e3eb.png?size=256&format=auto"
    },
    {
      "rank": 4,
      "server_id": "679875946597056683",
      "name": "VALORANT",
      "profile_url": "https://discord.com/servers/valorant-679875946597056683",
      "invite_url": "https://discord.gg/valorant-679875946597056683",
      "about": "This is the official Discord server for the free-to-play first-person hero shooter developed and published by Riot Games: VALORANT.\n\nOur server is English speaking but open to all regions. We host community events and keep our users up to date with the latest VALORANT news and updates.\n\nFeel free to talk about the game, its esports, or about anything else in our server!",
      "about_highlights": [
        "📰 Latest VALORANT news",
        "🎉 Fun community events",
        "🎮 Talk about your favourite esports",
        "👥 Find people to play with"
      ],
      "approximate_online": 336814,
      "approximate_members": 3115569,
      "icon_url": "https://cdn.discordapp.com/icons/679875946597056683/10240ea5382f59bec67c9ee580825586.png?size=256&format=auto"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
