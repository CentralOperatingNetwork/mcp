// Check one Solana coin with the CON MCP server. Node 18 or newer, no dependencies.
//   node check-coin.mjs <mint address>
const URL = "https://www.centralonet.com/mcp";

const mint = process.argv[2];
if (!/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(mint ?? "")) {
  console.error("Usage: node check-coin.mjs <Solana mint address>");
  process.exit(2);
}

async function call(method, params, id = 1) {
  const res = await fetch(URL, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });
  const body = await res.json();
  if (body.error) throw new Error(`${res.status} ${body.error.message}`);
  return body.result;
}

const result = await call("tools/call", { name: "check_coin", arguments: { mint } });

// Every tool answers with readable text and, where it has one, a structured object.
for (const part of result.content ?? []) if (part.type === "text") console.log(part.text);
if (result.structuredContent) console.log(JSON.stringify(result.structuredContent, null, 2));
