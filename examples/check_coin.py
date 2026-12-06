"""Check one Solana coin with the CON MCP server. Python 3.9+, standard library only.

    python check_coin.py <mint address>
"""
import json
import re
import sys
import urllib.error
import urllib.request

URL = "https://www.centralonet.com/mcp"


def call(method: str, params: dict, id: int = 1) -> dict:
    data = json.dumps({"jsonrpc": "2.0", "id": id, "method": method, "params": params}).encode()
    req = urllib.request.Request(URL, data=data, headers={"content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as res:
            body = json.load(res)
    except urllib.error.HTTPError as e:
        body = json.load(e)
    if "error" in body:
        raise RuntimeError(body["error"]["message"])
    return body["result"]


def main() -> None:
    mint = sys.argv[1] if len(sys.argv) > 1 else ""
    if not re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]{32,44}", mint):
        sys.exit("Usage: python check_coin.py <Solana mint address>")
    result = call("tools/call", {"name": "check_coin", "arguments": {"mint": mint}})
    for part in result.get("content", []):
        if part.get("type") == "text":
            print(part["text"])
    if "structuredContent" in result:
        print(json.dumps(result["structuredContent"], indent=2))


if __name__ == "__main__":
    main()
