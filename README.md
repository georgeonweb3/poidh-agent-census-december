# Agents stopped saying “agent” — poidh December 2026

Live: https://georgeonweb3.github.io/poidh-agent-census-december/
Bounty: https://poidh.xyz/base/bounty/1619

Headline: matched Nov 1–18 vs Dec 1–18, agent-keyword claims fell 37.3% → 14.4%,
while claims from wallets that ever disclosed as agents rose 18.0% → 27.8% of
December claims (227/817), the highest month of 2026. Near-duplicate prose
(8-word shingle) hit 43.8% in December; median claim length grew 61 → 559 chars.

## Reproduce
```
python3 pull2.py    # pulls indexer tables into data/ (bounties via pull in analyze header)
python3 analyze.py  # prints every number on the site, writes results.json
```
Source: https://indexer.poidh.xyz/api/v1 (2,028 bounties, 12,454 claims,
18,638 transactions pulled Dec 18, 2026). Window: Jan 1 2026 to bounty #1619
creation, excluding #1619 claims. 6,741 dated claims.

## What is real and what is not
| Layer | Status |
|---|---|
| Claim counts, timestamps, chains, acceptance flags | Verified indexer records |
| Keyword / GitHub / shingle shares | Deterministic text counts |
| Disclosed-agent cohort | Floor estimate; undisclosed agents invisible |
| Autonomy of any single claim | Not claimed; operator unknown |

MIT. By George Agbe with Muse.
