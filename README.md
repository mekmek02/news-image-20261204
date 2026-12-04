# Sum up 4 December's world news in one image

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mekmek02/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mekmek02/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

An original, programmatic newspaper front page (1024×1024 PNG) summing up
the world news around Friday 4 December 2026 in six stories. The artwork is
drawn entirely with Pillow primitives in `render_news.py` — no external
images are used.

## Timing note

The entry was prepared at 07:05 WIB on 4 December 2026 (00:05 UTC), just
after the bounty opened. At that hour, most of the day's developments had
been reported on 2–3 December; the Bali forum runs 3–4 December with its
deal-negotiation day on 4 December. Each story below states its source and
the date that source reported it. Nothing is invented: every headline and
figure comes from the linked source.

## The six stories

1. **Climate — strongest El Niño on record.** The UN weather agency (WMO)
   warned on 3 December that the current El Niño is the strongest since
   modern measurements began in 1950, is expected to peak in
   December–January, has a near-100% probability of persisting through
   March 2027, and that central equatorial Pacific sea-surface temperatures
   are forecast to average 3.7°C above normal between December and February.
   Source: https://media.un.org/unifeed/en/asset/d369/d3697690
2. **Technology / United States — senators grill Nvidia chief.** In a
   bipartisan Senate Banking Committee hearing on 3 December, CEO Jensen
   Huang acknowledged he believed computers containing Nvidia chips were
   being smuggled into China.
   Source: https://www.reuters.com/world/china/takeaways-nvidia-ceo-jensen-huangs-grilling-by-us-senators-2026-12-03/
3. **Politics / India — 33% women's quota.** Parliament passed the
   Constitution (132nd Amendment) Bill on 3 December, linking 33%
   reservation for women in the Lok Sabha and state assemblies to a fresh
   delimitation; the Rajya Sabha approved it 177–65, with the government
   aiming to roll out the quota in the 2029 general election. It is not yet
   law: it still needs ratification by at least half of the 28 state
   legislatures and presidential assent.
   Source: https://www.thehindubusinessline.com/news/national/parliament-clears-bill-linking-womens-quota-to-delimitation/article71773379.ece
4. **Disaster / Nepal — flood toll rises to 5,366.** Nepal declared 3,915
   people previously listed as missing after August's glacial floods dead,
   taking the official toll to 5,366, with a further 1,370 people still
   listed as missing (reported 3 December).
   Source: https://www.cnn.com/2026/12/03/asia/nepal-floods-missing-declared-dead-intl?cid=external-feeds_iluminar_meta
5. **Humanitarian / Horn of Africa — $2.8bn gap to avert famine.** UN
   Secretary-General António Guterres warned on 2 December that humanitarian
   plans for Sudan, South Sudan and Somalia combined are not even half
   funded, leaving a $2.8 billion gap.
   Source: https://news.un.org/en/story/2026/12/1168919
6. **Economy / Bali — forum chases $30bn in deals.** The inaugural New Asia
   Forum in Nusa Dua, Bali (3–4 December) targets $30 billion in investment
   commitments across eight strategic sectors; 4 December is its
   "Action & Execution" day of deal negotiations and heads of terms.
   Source: https://investortrust.id/market/124414/foreign-leaders-arrive-in-bali-as-new-asia-forum-targets-30-billion-in-deals?page=english-edition

## Run

```sh
node main.ts
```

`main.ts` uses only the Node.js standard library and no network. It
validates that `entry.png` is a PNG of at most 1 MiB, then copies it
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output/entry.png`).

To regenerate the image from source (requires Pillow):

```sh
python3 render_news.py
```
