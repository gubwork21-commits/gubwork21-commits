[← Gagan Biradar](../README.md) · 01 / Industrial software · 29 December 2026

# Ohmic Labs and the second test bench

**I’d take the first meeting.** I’d ask the founders to walk me through one lab that added a second brand of battery tester. What did the lab pay for the expansion, who did the integration, and who signed off on the first result?

A battery lab can live with a homegrown script for years. My bet is that the buying window opens when the lab adds equipment and needs to compare new results with years of old data. If the software becomes the record engineers trust when approving a change, it has a reason to stay through the next equipment purchase.

## Why this team

[Ohmic Labs](https://ohmic.io/) lets engineers design a test protocol and export it to Maccor, Neware and Arbin equipment. Its site features a Moment Energy engineer describing the difficulty of working across testing systems. That’s a useful lead for a reference call. It leaves the size of the software budget open.

[The founders](https://ohmic.io/team) have worked on both sides of the problem. Michael R. Plews led battery testing in California for Form Energy. Sanjeev Datta built test infrastructure at QuantumScape and Tesla.

**The strongest counterargument** comes from [NI](https://www.ni.com/en/about-ni/newsroom/news-releases/ni-announces-software-defined-battery-lab-solution-to-accelerate.html), which already supports third-party battery cyclers. I’d compare the time from a protocol change to an approved result under both approaches. A faster export is worth little if the lab still repeats every validation step manually.

## What one installation can afford

![Illustrative first-year budget of 26 hours for installation and support per test bench.](../assets/bench.svg)

I used a hypothetical license to test the economics. The figures below are illustrative and independent of Ohmic Labs.

- **Buyer.** A USD 12,000 annual license needs to save 120 net engineering hours at USD 100 an hour to break even on labor. I’d ask which delayed test those hours would bring forward.
- **Vendor.** A 70% gross margin allows USD 3,600 in direct costs. After USD 1,000 in other direct costs, the vendor has 26 hours for installation and support at USD 100 per hour. I’d count founder time too.

| Year-one hours | Direct cost | Gross margin |
| ---: | ---: | ---: |
| 12 | USD 2,200 | 81.7% |
| 26 | USD 3,600 | 70.0% |
| 40 | USD 5,000 | 58.3% |

One extra engineering day of eight hours costs **6.7 percentage points of gross margin**. The model excludes sales, general R&D, renewals and separate services revenue.

## How many labs would it take?

I worked backward from USD 100 million in annual recurring revenue. At USD 12,000 per bench, it takes at least **8,334 paid benches**. At ten per site, that means **834 sites**. If buyers insist on the same USD 12,000 as a flat site fee, it takes **8,334 sites**.

The open question is whether enough qualifying labs exist. I’d start with a list of mixed-equipment sites, check how each one budgets for software and count only those with a reason to switch.

[Inspect the pricing and margin model](bench_model.py) · Python 3.9+ · Standard library only

## Three calls I’d make

I selected these interview prospects from public sources. Their inclusion implies no affiliation with me or Ohmic Labs.

1. **[EV Battery Solutions](https://evbatterysolutions.com/technology/) · Bengaluru.** Its lab lists Neware cyclers. I’d ask the test lead to describe the last protocol change, the hours spent checking results and who could approve a software purchase.
2. **[Volt14](https://volt14.com/) · Singapore.** It describes testing cells in-house. I’d ask what evidence the team would need to accept a result reproduced at a partner lab.
3. **[MaxEye](https://maxeyetech.com/batterymanagementsystemtest.php) · Bengaluru.** This integrator works in the adjacent field of battery management system testing. I’d ask which integration work customers pay to repeat and which parts they expect software to handle.

**My decision after those calls.** I’d pursue a second meeting if the team could document a paid expansion that took fewer vendor hours per bench and still passed the buyer’s quality review. If each new bench needs custom integration and the invoice stays flat, I’d pass on the expansion thesis.

---

[Next · The 86 campaigns that never ran an ad →](axp.md)
