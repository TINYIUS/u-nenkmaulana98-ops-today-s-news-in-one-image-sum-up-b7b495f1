# THE WORLD TODAY — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/TINYIUS/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/TINYIUS/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for the [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) bounty **"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"** ($5 in USDC, shared by the 10 best-ranked entries).

The program writes one image to `/output/entry.png`: a newspaper front page summing up Sunday 6 December 2026 — the F-16 down over Hormuz with the pilot rescued by a drone boat, the Reko Diq mine attack in Pakistan, Saudi defences downing a Houthi missile aimed at Riyadh, the ICE shooting in San Antonio, Gaza tent camps flooded by winter rains, Trump naming Mike Waltz as press secretary, and Gukesh drawing Game 8 of the world chess title match. Every story on the page names its source and the date 6 December 2026.

## The page

- **Lead story — F-16 goes down over Hormuz; pilot rescued by drone boat**
  (Associated Press, 6 Dec 2026): a U.S. Air Force F-16 went down near the
  Strait of Hormuz; the pilot ejected off Oman and was pulled from the sea
  by an unmanned Saronic Corsair drone boat.
- **Pakistan — Gunmen storm mine camp; foreign hostages seized**
  (Associated Press, 6 Dec 2026): attack on the Reko Diq copper-gold mine
  in Balochistan; five killed, about two dozen hostages still held,
  including two Australians.
- **Middle East — Saudi defences down Houthi missile aimed at Riyadh**
  (Agence France-Presse, 6 Dec 2026): a ballistic missile and a drone
  launched towards Riyadh were intercepted early Saturday.
- **United States — ICE agent shoots man in San Antonio**
  (Agence France-Presse, 6 Dec 2026): Jose Marcos Izaguirre shot after a
  traffic stop; police say critical, ICE says stable; two inquiries open.
- **Gaza — Rains flood Gaza tent camps as winter bites**
  (Associated Press, 6 Dec 2026): rain flooded camps housing about
  1.4 million displaced Palestinians; the U.N. counts 40,000 shelters
  damaged since November.
- **Washington — Trump names Mike Waltz as press secretary**
  (The Daily Jagran, 6 Dec 2026): the U.N. Ambassador starts on
  1 January 2027.
- **Sport — Gukesh draws Game 8 in world chess title match**
  (The Daily Jagran, 6 Dec 2026): D. Gukesh drew the eighth game against
  Uzbekistan's Javokhir Sindarov.

Every story on the page names its source and the date 6 December 2026.

## How it is built

`render.py` draws the page (masthead, lead story with an illustration,
six story cards with small scenes) with Pillow and writes
`assets/entry.png` (1024×1024, under 1 MiB). `main.ts` copies that image
to `/output/entry.png`. The program uses no network and is deterministic:
two runs write identical bytes.

## Run

```sh
node main.ts            # writes /output/entry.png
OUTPUT_DIR=/tmp/out node main.ts
```
