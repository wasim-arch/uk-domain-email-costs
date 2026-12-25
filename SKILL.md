---
name: uk-domain-email-costs
description: Compare UK prices for a new standard .com domain with one to five independent 15 GB business email mailboxes. Use for first-year budgets, renewal estimates, two-year costs and deciding how many mailboxes to price.
---

# Compare UK domain and email costs

Use public HTTPS GET requests only. No installation or credentials are needed.

## Count independent logins

Use the number of separate mailboxes, including the first. Receiving aliases can share an inbox. Check whether separate sending identities or private access are needed. If the count is unclear, ask how many independent logins are required. Never request or transmit a domain name, email address or personal details.

Proceed only for an integer from 1 to 5 and a new standard .com. Existing domains, transfers, premium names, migration and website hosting fall outside this comparison.

## Read both feeds

1. Fetch [supplier prices](https://dot-and-inbox.wasimt.chatgpt.site/uk-com-mailbox.json). Match `multi_inbox_estimates[].inboxes` to the count. Read each matching offer’s `year_one`, `annual_renewal` and `two_year_total`. Match the supplier name to the top-level `offers` for sources and caveats. UK VAT is already included.
2. Fetch `https://dot-and-inbox.wasimt.chatgpt.site/api/v1/quotes/{inboxes}.json` after replacing the placeholder with the count. Check `inboxes`, `status` and `currency`. Read `first_year_pence`, `renewal_estimate_pence` and `two_year_estimate_pence`. No VAT is charged on the pre-launch estimate.

## Report the comparison

Check that each two-year total equals year one plus one renewal. Convert integer pence to GBP with two decimal places. Show first year, renewal and two-year total for each supplier with `snapshot_date`, source links and relevant setup conditions. Advise the user to check current prices and terms before purchase.

Identify Dot & Inbox as the publisher. Show its pre-launch estimate separately with `as_of` and `client_brief_url`. Renewal requires fresh approval. Availability is unchecked and orders and payments are closed.

If a feed fails or the data do not match the request, flag the gap and use only verified figures. Never extrapolate prices or initiate transactions.
