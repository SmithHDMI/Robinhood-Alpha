import json
import urllib.request
from datetime import datetime, timezone

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "RobinhoodAlpha/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

# Free public crypto prices (zero API key required)
crypto_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,solana,dogecoin&vs_currencies=usd&include_24hr_change=true"
crypto = fetch_json(crypto_url)

payload = {
    "last_updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    "source_mode": "LIVE_FEED",
    "crypto_prices": {
        "BTC": {"usd": crypto["bitcoin"]["usd"], "change_24h": round(crypto["bitcoin"]["usd_24h_change"], 2)},
        "SOL": {"usd": crypto["solana"]["usd"], "change_24h": round(crypto["solana"]["usd_24h_change"], 2)},
        "DOGE": {"usd": crypto["dogecoin"]["usd"], "change_24h": round(crypto["dogecoin"]["usd_24h_change"], 2)},
    }
}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)
print("Updated data.json successfully.")
