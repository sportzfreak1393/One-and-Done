# GTA VI vehicle registry

Every known vehicle in *Grand Theft Auto VI*, grouped by the classes the in-game vehicle database uses, with the in-game brand and model, the real-world car it most resembles, and how sure we are that it exists.

Snapshot date: **12 December 2026** (the game launched on PS5 and Xbox Series X|S on 19 November 2026).

The data lives in [`data/vehicles.psv`](data/vehicles.psv). [`vehicles.csv`](vehicles.csv) and this file are generated from it with `python3 gta6-registry/tools/build_registry.py`. Edit the `.psv` and rerun the script instead of editing the tables by hand.

## How to read the registry

**Status**

| Status | Meaning |
|---|---|
| Confirmed (Rockstar material) | Shown in Rockstar's own material: Trailer 1 (Dec 2023), Trailer 2 (May 2025), official screenshots, the pre-order or Ultimate Edition bonuses, or the West Coast Customs builds made for launch. |
| Confirmed (in game) | In the launch game's vehicle database, as recorded by the GTA Wiki, but not shown in pre-release Rockstar material. |
| Speculative (leak only) | Seen in the September 2022 development leak and not found in the launch database. These may have been cut, renamed or held back for *GTA Online*. |

**Seen in** lists where each vehicle appeared. "2022 leak" marks vehicles that also showed up in the leaked footage.

**Real-world inspiration** is always community-identified. Rockstar never names the real cars it parodies. The **Match** column says how solid that identification is:

- **strong**: the design is a close match that the community broadly agrees on.
- **likely**: a partial match, or inferred from the nameplate's history in earlier games (for example the Dominator has always been a Mustang). Treat these as educated guesses.
- **unidentified**: no agreed match yet. Many new VI nameplates are still being documented after launch.

**Brand** is the badge shown in the game. A dash means the vehicle database showed no manufacturer for it. A few nameplates moved to new brands in VI (for example the Sultan is now an Emperor, the Zorrusso a Granforma and the Contender a Karin).

## Official Rockstar highlights

- **Pre-order bonus (Vintage Vice City Pack):** '55 Vapid Stanier, with the Shore Court garage.
- **Ultimate Edition:** '95 Grotti Cheetah, '67 Vapid Dominator Buggy (with the Paradise Garage), an Army-fatigue Dinka Enduro and Crest Kayak at Jason's safehouse, a Shitzu Squalo boat, and a Retro Build modkit for Jason's Vapid Ganado.
- **West Coast Customs real-life builds (November 2026):** Grotti Cheetah, Pegassi Tempesta (police version), Progen Emerus, Invetero Coquette, Albany Buccaneer (lowrider) and Albany Manana, each shown beside Rockstar's in-game screenshot. Reports did not say which Coquette generation was built; it is tagged on the base Coquette here.
- **Standout vehicles:** named one-off versions that the game tracks in 25 themed collections. Known examples are Dante's Vitello, Andrew Node's Thrax, the 1010 Cheetah, the Honeycomb, Royal Ruby and Black Widow Emerus, the Gentrifier Comet and the Chameleon Elegy. They are variants of vehicles below, so they are not counted separately.
- **Trailers** (18 types) are left out of the counts. They include bale, boat, box, quad, advertising, baggage, car, container, food, fuel, generator, gooseneck, grain, livestock, motorcycle, smoker, tipper and utility trailers.

## Sources

- GTA Wiki, [Vehicles in GTA VI](https://gta.fandom.com/wiki/Vehicles_in_GTA_VI) and each vehicle's own page (launch database list, class, trailer sightings, and the "Influence" sections used for real-world matches). Read 12 Dec 2026.
- Rockstar's Ultimate Edition and pre-order announcement, as reported by [Gematsu, 24 Jun 2026](https://www.gematsu.com/2026/06/grand-theft-auto-vi-pricing-ultimate-edition-and-pre-order-bonuses-announced).
- West Coast Customs builds: [Gagadget, 7 Nov 2026](https://gagadget.com/en/733251-six-real-cars-built-to-match-gta-vis-miami-rides/) and [TechWiser](https://techwiser.com/gta-6-west-coast-customs-cars/).
- Trailer car identifications: [Jalopnik](https://jalopnik.com/these-are-the-cars-of-grand-theft-auto-vi-and-the-real-1851075808), [Maxim](https://www.maxim.com/entertainment/meet-the-real-life-cars-that-inspired-the-gta-vi-trailer) and [PakWheels (Trailer 2)](https://www.pakwheels.com/blog/?p=208936).
- Where neither the wiki nor these articles name a match, a "likely" match comes from the nameplate's history in *GTA V* and *GTA Online*.
