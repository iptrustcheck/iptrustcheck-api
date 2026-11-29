// Node.js 18+ (built-in fetch). Run: node node.mjs 8.8.8.8
const target = process.argv[2] || "";
const url = "https://iptrustcheck.com/json" + (target ? "/" + encodeURIComponent(target) : "");
const res = await fetch(url);
const ip = await res.json();
if (ip.error) {
  console.error(ip.error);
  process.exit(1);
}
console.log(`${ip.ip}: ${ip.city}, ${ip.country} (${ip.country_code}) - ${ip.org} - type: ${ip.type}`);
