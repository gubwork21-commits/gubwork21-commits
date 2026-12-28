[← Gagan Biradar](../README.md) · 02 / AI infrastructure · 29 December 2026

# The 86 campaigns that never ran an ad

**I built [axp.one](https://github.com/Gaganub/axp-one) and then tried to find the most misleading number in my own demo.** All 125 funded channels settled. In 86 cases the sponsor received a full refund because the campaign never ran an ad.

I went back to the campaign records from the [7 October 2026 benchmark](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/BENCHMARK.md). This was a controlled Solana Devnet test with fictional advertisers, one shared sponsor and test USDC.

## Follow the money

A winning bid reserves budget. The publisher submits a receipt after inserting a labeled ad into the application. An accepted receipt creates a charge. Replaying it adds nothing. The receipt establishes insertion, while human attention and purchases remain unmeasured. [Trace the request](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/docs/FLOWS.md)

Across 125 funded channels, **6.250 test USDC went in, 1.236 went to the publisher and 5.014 went back to the sponsor**. I matched the 125 opening and 125 closing records in the exported reports. All funded channels reconciled after recovery. The [benchmark report](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/BENCHMARK.md) still flags nine model requests with unknown usage, so I wouldn’t infer an operating margin from this run.

![The 128 planned campaigns split into 39 with deliveries, 65 without deliveries in active groups, 21 in idle groups and 3 expired openings.](../assets/campaigns.svg)

Each column represents one isolated group of eight planned campaigns, sorted by deliveries. Three openings expired in separate groups. The allocator needed all eight campaigns to start a group, so **21 funded campaigns never got to compete**. In the 13 active groups, another **65 received no deliveries**.

Each idle group also took 64 potential requests out of the run. That accounts for 192 of the 200 missing completions. The benchmark finished **824 of 1,024** planned requests.

## Same spend, 67% more campaigns?

In every active group, two campaigns served 26 ads each. Together, those pairs accounted for **676 of 824 deliveries (82%)**. A third campaign in each group served 10 to 12 ads. The other five served none. Why exactly three?

1. The [spending cap](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/packages/network-scale/profile.mjs) was 40,000 base units per campaign. Each delivery cost 1,500. A campaign could fund 26 deliveries, since a 27th would cost 40,500 in total.
2. Each active group delivered 62 to 64 ads. Two campaigns could cover only 52. **All 13 groups used the fewest campaigns mathematically possible** at that price and volume.
3. Now halve the cap to 20,000. Each campaign can pay for 13 ads. Four cover only 52 again, so each group would need at least five.

| Cap per campaign | Max ads per campaign | Min. campaigns overall |
| ---: | ---: | ---: |
| 40,000 actual | 26 | 39 |
| 20,000 scenario | 13 | 65 |

Holding price and deliveries per group constant, the minimum rises **66.7%** with no extra spend. I calculated this lower bound without rerunning the auction. The auction might fail to fill the same volume. The calculation alone cannot tell us why specific campaigns won.

## What would earn a real budget?

I’d run a pilot with one publisher and one advertiser. Randomly assign eligible users to a sponsored placement or a holdout. Keep the organic answer independent in both groups. Agree on the conversion window and minimum useful lift before launch.

- **Advertiser.** Did incremental gross profit from the additional orders cover the ad spend?
- **Publisher.** After inference, delivery and support costs, did contribution per eligible user improve without a material drop in retention?

I’d want a renewal at an unsubsidized price. The campaign count alone can’t tell me whether a customer will pay again.

## Reproduce the result

[Python audit](auction_audit.py) · [Campaign export](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/artifacts/network-scale/devnet-funded-acceptance.json) · [Transaction export](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/artifacts/network-scale/devnet-funded-verification.json)

From the `notes` directory, run the first two commands with Python 3.9+ using the included snapshot. For the last command, download the two raw JSON files above into the same directory. The check compares the exports locally and makes no network calls.

```sh
python3 auction_audit.py
python3 auction_audit.py --cap 20000
python3 auction_audit.py --check devnet-funded-acceptance.json devnet-funded-verification.json
```

---

[← Previous · Ohmic Labs and the second test bench](second-bench.md) · [Back to profile](../README.md)
