#!/usr/bin/env bash
# Substack API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Substack API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search technology
#   bash examples/curl.sh publication https://astralcodexten.substack.com       # 专栏主页链接 / a newsletter url
#   bash examples/curl.sh publication_posts https://astralcodexten.substack.com
#   bash examples/curl.sh post "<post url>"                                     # posts 结果里的 url / the url from a posts result
#   bash examples/curl.sh comments "<post url>"
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|publication|publication_posts|post|comments> <value>"}
value=${2:?"value: a keyword, a newsletter url or a post url"}

case "$action" in
  search)                                            params="{\"keyword\":\"$value\"}" ;;
  publication | publication_posts | post | comments) params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, publication, publication_posts, post or comments)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"substack\",\"action\":\"$action\",\"params\":$params}"
echo
