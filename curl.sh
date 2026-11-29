#!/bin/sh
# Your IP as plain text
curl -s https://iptrustcheck.com/ip

# Full JSON about any IP
curl -s "https://iptrustcheck.com/json/8.8.8.8?pretty"
