# UK .com and business email costs

Compare the first year, annual renewal and two-year cost of a new standard .com domain with **one to five independent 15 GB mailboxes**. Count separate logins. If `sales@` and `hello@` both deliver to one inbox, you may only need one mailbox. Check whether you can send from both addresses.

## Example for two mailboxes

These GBP figures cover the domain and both mailboxes. The two-year estimate adds one renewal at the listed price. Renewal prices can change.

| Supplier | First year | Renewal | Two years |
| --- | ---: | ---: | ---: |
| [OVHcloud UK](https://www.ovhcloud.com/en-gb/domains/tld/com/) | £12.73 | £18.73 | £31.46 |
| [One Business Village](https://www.obv.one/business-email) | £76.00 | £76.00 | £152.00 |

The [supplier price snapshot and sources](https://dot-and-inbox.wasimt.chatgpt.site/uk-com-mailbox.json) cover two suppliers as of 24 December 2026, including UK VAT. Check current prices, domain ownership and setup with each supplier. OVHcloud requires activation of the included mailbox. One Business Village offers managed setup.

**Separate pre-launch estimate.** Dot & Inbox publishes both feeds. Its [printable two-mailbox estimate](https://dot-and-inbox.wasimt.chatgpt.site/quote/2/) dated 25 December 2026 shows £48.39 for year one and £48.39 for renewal, or £96.78 over two years. No VAT is charged. Orders are closed.

## Use the free API without installing anything

Open the [two-mailbox JSON](https://dot-and-inbox.wasimt.chatgpt.site/api/v1/quotes/2.json) and replace `2` with a digit from `1` to `5`. See the [API guide](https://dot-and-inbox.wasimt.chatgpt.site/agents/), [OpenAPI definition](https://dot-and-inbox.wasimt.chatgpt.site/openapi.json) or [all five estimates](https://dot-and-inbox.wasimt.chatgpt.site/api/v1/quotes.json).

Only the mailbox count is needed. No API key, personal details or domain name are required. This tool cannot check availability, register a domain, create mailboxes or take payment.

## Run locally

From the repository directory, use Python 3.10 or later. The command line uses the standard library and fetches both public feeds over HTTPS.

```sh
python3 compare.py 2
python3 compare.py 2 --json
```

Run the offline tests with `python3 -m unittest`.

## Use with an agent

The [Agent Skill](SKILL.md) works with HTTP GET alone. Copy it into `.agents/skills/uk-domain-email-costs/` for Codex or `.claude/skills/uk-domain-email-costs/` for Claude Code, keeping the filename `SKILL.md`.

For an optional local MCP server, install the Python SDK (`mcp==1.30.0`) in a virtual environment and run the server over standard input and output.

```sh
python3 -m pip install -r requirements.txt
python3 server.py
```

Configure your MCP client to launch the environment’s Python interpreter with the absolute path to `server.py`. Call `compare_uk_domain_email` with `{"inboxes": 2}`.

## Licence

[MIT](LICENSE)
