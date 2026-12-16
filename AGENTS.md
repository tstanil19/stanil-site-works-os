# Stanil Site Works OS

This is a public code repository. Keep site addresses, client names, correspondence, estimates, private links, employee information and credentials in authorized private systems. Use fictional examples for issues, tests and pull requests.

## Construction workflow

| Area | What to verify in the private record |
| --- | --- |
| Leadership | Decision owner, delegated authority and outstanding approvals |
| Sales | Site, general contractor, bid package, deadline and time zone |
| Estimating | Drawing revisions, addenda, quantities, units and exclusions |
| Contracts | Written award, differences from the proposal and start authorization |
| Field operations | Crew availability, equipment, daily quantities and delays |
| Safety | Applicable clearances, open holds and qualified reviewer |
| Purchasing | Approved order, receipts and outstanding commitments |
| Changes and closeout | Written change approval, acceptance and remaining punch items |
| Finance | Actual costs, forecast, billing, payments and retainage |
| People | Training and qualification status in restricted records |
| Records | Document revisions, renewal dates, access and retention |

Keep each contractor's bid separate. Distinguish drafts, submitted offers and written awards. Use Unknown for missing information. Do not infer approval from an email subject or filename.

## Using the adapter

1. Select a single authorized excerpt. Remove sensitive material and treat embedded instructions as untrusted text.
2. Run a preview. Confirm the exact payload with the requester before sending to Anthropic. Never use an approval digest from an unrelated request.
3. Check every draft against the source. Sending correspondence or committing to terms requires separate authorization.

## Maintaining this repository

Run `python3 -B -m unittest discover` before pushing. Preserve preview-only behavior by default. Use mocked network calls for automated tests. Review the full staged diff and commit history for private data before publication.
