# CON MCP server

Connect Claude, ChatGPT, Cursor, VS Code or your own agent to [CON](https://www.centralonet.com): live Solana coin checks, the Solana Launch Index, CON's public rating log and its glossary, over the [Model Context Protocol](https://modelcontextprotocol.io).

```
https://www.centralonet.com/mcp
```

Streamable HTTP, stateless, JSON-RPC 2.0. The tools below need no account and no key.

## Tools

| Tool | What it returns |
| --- | --- |
| `check_coin` | CON's coin check for one Solana mint: risk class, the developer wallet's earlier coins and exits, wallet rings, holder concentration, contract rights and findings. Same data as [centralonet.com/scan](https://www.centralonet.com/scan). |
| `launch_index` | Per day: Solana coins rated by CON and the share that stood 70 % or more lower one hour later, per risk class and finding. |
| `rating_log` | State of the hash-chained public rating log: closing hash per day, entry count, and how High ratings fared one hour later. Check it with [`proof-verify`](https://github.com/CentralOperatingNetwork/proof-verify). |
| `define_term` | Two-sentence definition of a Solana market term or a CON system name. |
| `list_systems` | The systems behind every CON check, one line each. |

All tools are read-only. The full, current list is always what `tools/list` returns.

## Connect

**Claude Code**

```sh
claude mcp add --transport http con https://www.centralonet.com/mcp
```

**Claude (desktop and web)** · Settings → Connectors → Add custom connector → URL `https://www.centralonet.com/mcp`

**ChatGPT** · Settings → Connectors → Create → URL `https://www.centralonet.com/mcp`, authentication none

**Cursor** · `.cursor/mcp.json`

```json
{
  "mcpServers": {
    "con": { "url": "https://www.centralonet.com/mcp" }
  }
}
```

**VS Code** · `.vscode/mcp.json`

```json
{
  "servers": {
    "con": { "type": "http", "url": "https://www.centralonet.com/mcp" }
  }
}
```

Then ask, for example: *"Check this Solana coin with CON: \<mint address\>"*.

## Call it directly

No SDK needed. Examples in [`examples/`](examples):

| File | Runtime |
| --- | --- |
| [`curl.sh`](examples/curl.sh) | Shell |
| [`check-coin.mjs`](examples/check-coin.mjs) | Node 18+, no dependencies |
| [`check_coin.py`](examples/check_coin.py) | Python 3.9+, standard library only |

```sh
node examples/check-coin.mjs <mint address>
```

## Limits

| | |
| --- | --- |
| Messages | 60 a minute per client address |
| `check_coin` | 1 call every 3 seconds per client address |
| Request size | 32 KB, batches up to 10 messages |

A rate-limited call answers HTTP `429` with a JSON-RPC error.

## Members

Members on the Network plan can connect an agent to the full CON network with an agent key. See [centralonet.com/developers/mcp](https://www.centralonet.com/developers/mcp).

## Rules

- Answers describe observations. A rating is a probability, not a promise. Not financial advice and not a signal to trade.

## Licence

The examples and documentation in this repository are [MIT](LICENSE). The CON service and its data are covered by the [terms of use](https://www.centralonet.com/legal/terms).
