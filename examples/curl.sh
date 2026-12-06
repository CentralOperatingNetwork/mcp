#!/bin/sh
# Call the CON MCP server with curl. Usage: ./curl.sh <mint address>
set -eu
URL="https://www.centralonet.com/mcp"
MINT="${1:?usage: ./curl.sh <mint address>}"

# List the tools
curl -sS "$URL" -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
echo

# Check one coin
curl -sS "$URL" -H 'content-type: application/json' \
  -d "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/call\",\"params\":{\"name\":\"check_coin\",\"arguments\":{\"mint\":\"$MINT\"}}}"
echo
