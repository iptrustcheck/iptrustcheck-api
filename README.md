# IP Trust Check API

Free API to get **your public IP address**, or the **location, network and VPN / proxy / Tor status of any IP**, as JSON.
No sign-up, no API key, HTTPS, CORS enabled.

Website: https://iptrustcheck.com/ · Docs: https://iptrustcheck.com/ip-api/

[![What is my IP address](https://iptrustcheck.com/badge.svg?static=1)](https://iptrustcheck.com/)

## Endpoints

| Request | Answer |
|---|---|
| `GET https://iptrustcheck.com/ip` | Your IP address as plain text |
| `GET https://iptrustcheck.com/json` | JSON about your own IP |
| `GET https://iptrustcheck.com/json/8.8.8.8` | JSON about any IPv4 or IPv6 address |
| `?lang=fr` | Place names in another language when available (de, es, fr, pt, ru…) |
| `?pretty` | Indented JSON |

## Quick start

```bash
curl https://iptrustcheck.com/ip
curl https://iptrustcheck.com/json/1.1.1.1
```

```js
const ip = await (await fetch("https://iptrustcheck.com/json")).json();
console.log(ip.ip, ip.country_code, ip.vpn);
```

```python
import requests
ip = requests.get("https://iptrustcheck.com/json/8.8.8.8", timeout=10).json()
print(ip["country"], ip["org"], ip["type"])
```

More examples: [curl.sh](curl.sh) · [node.mjs](node.mjs) · [python.py](python.py) · [php.php](php.php) · [browser.html](browser.html)

## Example answer

```json
{
  "ip": "8.8.8.8",
  "version": 4,
  "scope": "public",
  "country": "United States",
  "country_code": "US",
  "region": "California",
  "city": "Mountain View",
  "latitude": 37.422,
  "longitude": -122.085,
  "asn": 15169,
  "org": "Google LLC",
  "registered_country": "United States",
  "registered_country_code": "US",
  "rir": "ARIN",
  "anycast": true,
  "type": "hosting",
  "vpn": false,
  "tor": false,
  "hosting": true,
  "risk": "medium",
  "details": "https://iptrustcheck.com/ip-lookup/?ip=8.8.8.8",
  "attribution": "IP geolocation by DB-IP.com (CC BY 4.0)"
}
```

## Fields

| Field | Meaning |
|---|---|
| `scope` | `public`, `private` (LAN) or `reserved`. Only public addresses have a location. |
| `country_code` | ISO code of the country where the address is used |
| `registered_country_code`, `rir` | Country where the block is registered, and the registry (ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC) |
| `asn`, `org` | Network (autonomous system) and its owner |
| `anycast` | `true` when the same address is served from many places (public DNS, CDNs) |
| `type` | `isp`, `hosting`, `vpn`, `tor`, `private` or `reserved` |
| `risk` | `low`, `medium` or `high`, a simple summary of the type |

## Limits

- Your own IP (`/ip`, `/json`): no fixed limit, fair use.
- Other IPs (`/json/…`): 30 lookups per minute per client IP. Above that: HTTP 429 with `Retry-After`.
- Results are best estimates: city locations are approximate and VPN detection is never 100%.

## "My IP" badge for your website

Show every visitor their own IP address:

```html
<a href="https://iptrustcheck.com/"><img src="https://iptrustcheck.com/badge.svg" alt="What is my IP address" height="20"></a>
```

Options: `style=blue|dark|green`, `show=country`, `lang=fr|es|de|…`, `static=1` (fixed text, for READMEs and e-mail, because they cache images).
Badge maker: https://iptrustcheck.com/ip-badge/

## Attribution

Free for personal and commercial use. Location data comes from [DB-IP](https://db-ip.com) under CC BY 4.0, so please credit it when you show locations, for example: "IP data by IP Trust Check and DB-IP".

## License

The examples in this repository are under the MIT license.