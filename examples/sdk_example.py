"""Discord scraper API: DataGuru Python SDK example.

Runs DataGuru's Discord APIs and prints the JSON they return:
  - Discord Server Details: $0.0022 per successful request ($2.20 per 1,000)
  - Discord Server Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py discord-server
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def discord_server(dg):
    """Discord Server Details: Scrape Discord server metadata, member counts, online users, description, and invite info."""
    return dg.call(
        "discord-server",
        target="midjourney",
    )


def discord_search(dg):
    """Discord Server Search: Search public Discord servers and communities by keyword."""
    return dg.call(
        "discord-search",
        query="gaming",
    )


EXAMPLES = {
    "discord-server": discord_server,
    "discord-search": discord_search,
}
DEFAULT = ['discord-server', 'discord-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
