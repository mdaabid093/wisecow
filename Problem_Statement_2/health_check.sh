#!/bin/bash


URL="${1:-http://localhost:4499}"


CODE=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$URL")

if [[ $CODE =~ ^[23] ]]; then
    echo "$(date): UP - $URL returned $CODE"
else
    echo "$(date): DOWN - $URL returned $CODE"
    exit 1
fi