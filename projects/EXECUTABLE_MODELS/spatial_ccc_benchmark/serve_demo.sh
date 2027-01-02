#!/bin/sh
# (Re)start the browser demo in the background on http://127.0.0.1:8071/
#   PORT=9000 serve_demo.sh   uses another port. Log: /tmp/spatial_ccc_demo.log
set -e
cd "$(dirname "$0")/../../.." > /dev/null
port=${PORT:-8071}
site=$PWD/.cache/spatial_ccc/demo
[ -f "$site/index.html" ] || just spatial-ccc-benchmark demo
# Stop only an earlier copy of this same server.
pkill -f "http.server $port --bind 127.0.0.1 --directory $site" && sleep 1 || true
nohup python3 -m http.server "$port" --bind 127.0.0.1 --directory "$site" > /tmp/spatial_ccc_demo.log 2>&1 < /dev/null &
sleep 1
curl -sf -o /dev/null "http://127.0.0.1:$port/" && echo "http://127.0.0.1:$port/"
