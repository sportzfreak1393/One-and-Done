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

## At a glance

- **309** vehicles in total
- **118** confirmed in Rockstar material (trailers, screenshots, editions, WCC builds)
- **170** confirmed only by the launch game's vehicle database
- **21** speculative (2022 leak only)
- **116** nameplates new to the series
- **69** with no agreed real-world inspiration yet

| Group | Vehicles |
|---|---|
| Cars | 157 |
| Bikes | 29 |
| Watercraft | 28 |
| Aircraft | 17 |
| Service vehicles | 48 |
| Other vehicles | 9 |
| Speculative: seen in the 2022 leak, not in the launch game | 21 |

## Cars

### Coupes (18)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Obey 8F Drafter | Obey | 8F Drafter | No | Confirmed (Rockstar material) | Screenshots | 2018 Audi RS5 Coupe | strong |
| Declasse Akane | Declasse | Akane | Yes | Confirmed (Rockstar material) | Trailer 1, Screenshots, 2022 leak | 2nd-gen Chevrolet Aveo/Sonic hatchback (VW Golf Mk7 and Corolla E210 front cues) | strong |
| Übermacht APOC | Übermacht | APOC | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '93 Dundreary Arcturus | Dundreary | Arcturus | Yes | Confirmed (in game) | 2022 leak | Not yet identified | unidentified |
| '85 Dinka Blista | Dinka | Blista | No | Confirmed (in game) | Game only | Honda CR-X (Blista Compact lineage) | likely |
| Übermacht Cypher | Übermacht | Cypher | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | BMW M2 (F87), with BMW 8 Series headlights | strong |
| '90 Annis Elegy | Annis | Elegy | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Nissan Skyline GT-R (R32/R33 blend) | strong |
| Fathom FR36 | Fathom | FR36 | No | Confirmed (in game) | Game only | Infiniti G35 coupe (V35) | strong |
| '85 Karin Futo | Karin | Futo | No | Confirmed (Rockstar material) | Trailer 1, 2022 leak | Toyota Corolla Levin AE86 | strong |
| '32 Vapid Hustler | Vapid | Hustler | No | Confirmed (Rockstar material) | Screenshots | 1932-34 Ford coupe hot rod | strong |
| '90 Willard Lasso | Willard | Lasso | Yes | Confirmed (in game) | Game only | Buick Reatta convertible (per GTA Wiki trailer ID) | likely |
| Ascot Paragon | Ascot | Paragon | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Maibatsu Penumbra | Maibatsu | Penumbra | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots, 2022 leak | 4th-gen Mitsubishi Eclipse | strong |
| '97 Maibatsu Penumbra FF | Maibatsu | Penumbra FF | No | Confirmed (Rockstar material) | Screenshots | 2nd-gen Mitsubishi Eclipse | strong |
| '82 Imponte Ruiner | Imponte | Ruiner | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | 3rd-gen Pontiac Firebird / Chevrolet Camaro mix | strong |
| Benefactor Schutzen | Benefactor | Schutzen | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Emperor Vectre | Emperor | Vectre | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | Lexus RC F | strong |
| Buckingham Windsor Drop | Buckingham | Windsor Drop | No | Confirmed (in game) | Game only | Rolls-Royce Dawn | strong |

### Muscle (26)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| '55 Declasse Bobcat 500 | Declasse | Bobcat 500 | Yes | Confirmed (in game) | Game only | 1955 Chevrolet Bel Air / 150 (nameplate and year) | likely |
| '65 Albany Buccaneer | Albany | Buccaneer | No | Confirmed (Rockstar material) | Screenshots, West Coast Customs build | 1963-65 Buick Riviera | strong |
| '65 Dundreary Chino | Dundreary | Chino | No | Confirmed (Rockstar material) | Trailer 1, Screenshots, 2022 leak | 1962-66 Lincoln Continental | strong |
| '64 Invetero Coquette | Invetero | Coquette | No | Confirmed (Rockstar material) | Screenshots | Chevrolet Corvette C2 Sting Ray | strong |
| '59 Albany Devanity | Albany | Devanity | Yes | Confirmed (in game) | Game only | 1959 Cadillac (Eldorado / Series 62) | likely |
| '72 Deviant | — | Deviant | No | Confirmed (in game) | Game only | AMC Javelin (GTA Online Schyster Deviant lineage) | likely |
| Vapid Dominator | Vapid | Dominator | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Ford Mustang (modern generation) | likely |
| '65 Vapid Dominator | Vapid | Dominator | Yes | Confirmed (in game) | Game only | 1965 Ford Mustang | likely |
| Vapid Dominator ASP | Vapid | Dominator ASP | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | 2000 Ford Mustang SVT Cobra R | strong |
| Vapid Dominator GT | Vapid | Dominator GT | No | Confirmed (Rockstar material) | Screenshots | 2018-23 Ford Mustang (S550) convertible | strong |
| '70 Vapid Ganado | Vapid | Ganado | Yes | Confirmed (Rockstar material) | Screenshots, Ultimate Edition | 1970s Ford Ranchero-style low-riding pickup (Jason's car; Ultimate Edition Retro Build kit) | likely |
| '69 Bravado Gauntlet Custom | Bravado | Gauntlet Custom | No | Confirmed (Rockstar material) | Trailer 1, Screenshots, 2022 leak | 1969 Dodge Charger Daytona / 1970 Plymouth Superbird | strong |
| Bravado Gauntlet Hellfire | Bravado | Gauntlet Hellfire | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 2018 Dodge Challenger SRT Demon | strong |
| '50 Albany Hermes | Albany | Hermes | No | Confirmed (Rockstar material) | Screenshots | 1949-51 Mercury Eight lead sled | strong |
| '77 Albany Manana | Albany | Manana | No | Confirmed (Rockstar material) | West Coast Customs build | 1970s Cadillac Eldorado / Lincoln Continental Mark convertible | likely |
| '77 Imponte Phoenix | Imponte | Phoenix | No | Confirmed (in game) | Game only | 1977 Pontiac Firebird Trans Am | strong |
| '72 Declasse Picador | Declasse | Picador | No | Confirmed (Rockstar material) | Screenshots | 1971-72 Chevrolet El Camino | strong |
| '56 Vapid Slamvan | Vapid | Slamvan | No | Confirmed (in game) | Game only | 1956 Ford F-100 | likely |
| '68 Classique Stallion | Classique | Stallion | No | Confirmed (in game) | Game only | Late-1960s Buick Skylark / GM A-body convertible | likely |
| '55 Vapid Stanier | Vapid | Stanier | Yes | Confirmed (Rockstar material) | Pre-order bonus, Screenshots | 1955 Ford Fairlane / Crown Victoria | likely |
| '67 Transgressor | — | Transgressor | Yes | Confirmed (in game) | 2022 leak | Not yet identified | unidentified |
| '72 Declasse Tulip | Declasse | Tulip | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 1972 Chevrolet Chevelle Malibu | strong |
| '78 Declasse Tulip M-100 | Declasse | Tulip M-100 | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | 1978-81 Chevrolet Malibu coupe | strong |
| '74 Declasse Vamos | Declasse | Vamos | No | Confirmed (in game) | Game only | Chevrolet Nova (mix of generations) | strong |
| Declasse Vigero ZX Convertible | Declasse | Vigero ZX Convertible | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | 2016-18 Chevrolet Camaro SS Convertible | strong |
| '67 Declasse Yosemite | Declasse | Yosemite | No | Confirmed (in game) | Game only | 1967-72 Chevrolet C10 | likely |

### Off-Road (8)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| '77 BF Bandito | BF | Bandito | No | Confirmed (in game) | Game only | Volkswagen Baja Bug / dune buggy | likely |
| Mer-Can Blast | Mer-Can | Blast | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '67 Vapid Dominator Buggy | Vapid | Dominator Buggy | Yes | Confirmed (Rockstar material) | Ultimate Edition | 1967 Ford Mustang converted to a mud-bogging buggy | likely |
| '73 BF Injection | BF | Injection | No | Confirmed (in game) | Game only | Meyers Manx dune buggy | strong |
| Vapid Marshall | Vapid | Marshall | No | Confirmed (Rockstar material) | Screenshots | Chevrolet El Camino on a monster-truck chassis | strong |
| Mer-Can Outlaw | Mer-Can | Outlaw | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Polaris RZR-style side-by-side | likely |
| Bravado Swamp Blaster | Bravado | Swamp Blaster | Yes | Confirmed (in game) | Game only | Swamp buggy | likely |
| HVY Wastelander | HVY | Wastelander | No | Confirmed (in game) | Game only | Custom off-road hauler (no single production basis) | unidentified |

### Pickups (17)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Bravado Bison | Bravado | Bison | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 4th-gen Dodge Ram / 3rd-gen GMC Sierra | strong |
| '95 Bravado Bison 900 | Bravado | Bison 900 | Yes | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 2nd-gen Dodge Ram | strong |
| Bravado Bison 1800 | Bravado | Bison 1800 | Yes | Confirmed (Rockstar material) | Trailer 2, Screenshots | 5th-gen Ram 1500 | strong |
| Bravado Bison 3800 | Bravado | Bison 3800 | Yes | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 5th-gen Ram Heavy Duty | strong |
| '84 Vapid Bobcat XL | Vapid | Bobcat XL | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots, 2022 leak | 3rd-gen Chevrolet C/K extended cab | strong |
| Vapid Caracara 4x4 | Vapid | Caracara 4x4 | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | Ford F-150 Raptor (P552) | strong |
| Karin Contender | Karin | Contender | No | Confirmed (Rockstar material) | Screenshots | Toyota Tundra (badge moved to Karin in VI) | likely |
| Montagne Pickup | — | Montagne Pickup | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '86 Rancher | — | Rancher | No | Confirmed (in game) | Game only | Chevrolet K5 Blazer / Ford Bronco | likely |
| '84 Karin Rebel | Karin | Rebel | No | Confirmed (Rockstar material) | Screenshots, 2022 leak | 4th-gen Toyota Hilux Xtracab | strong |
| Reclaimer | — | Reclaimer | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '70 Reclaimer | — | Reclaimer | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Vapid Riata | Vapid | Riata | No | Confirmed (in game) | Game only | Ford Bronco (6th-gen pickup concept render) | strong |
| Vapid Sandking XL | Vapid | Sandking XL | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Ford F-350 Super Duty crew cab | likely |
| Vapid Sandking XT | Vapid | Sandking XT | No | Confirmed (in game) | Game only | 2020-22 Ford F-450 Super Duty | strong |
| '81 Walton | — | Walton | No | Confirmed (in game) | Game only | 1955 Chevrolet Task Force pickup | strong |
| Declasse Yosemite 1500 | Declasse | Yosemite 1500 | No | Confirmed (Rockstar material) | Screenshots | 1999-2002 Chevrolet Silverado 1500 (GMT800) | strong |

### Sedans (29)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Obey Animus | Obey | Animus | Yes | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 2nd-gen Audi S7 | strong |
| Karin Asterope GZ | Karin | Asterope GZ | No | Confirmed (Rockstar material) | Screenshots | 5th-gen Toyota Camry (XV30) | strong |
| Schyster Bogan | Schyster | Bogan | Yes | Confirmed (Rockstar material) | Screenshots, 2022 leak | 2nd-gen Chrysler Sebring | strong |
| '07 Bravado Buffalo | Bravado | Buffalo | No | Confirmed (in game) | Game only | 2006-10 Dodge Charger (LX) | likely |
| '19 Bravado Buffalo | Bravado | Buffalo | No | Confirmed (Rockstar material) | Trailer 1, Screenshots, 2022 leak | 2015-23 Dodge Charger (LD) | strong |
| Dinka Chavos XS | Dinka | Chavos XS | Yes | Confirmed (in game) | 2022 leak | 10th-gen Honda Accord | strong |
| '85 Albany Emperor | Albany | Emperor | No | Confirmed (in game) | Game only | Mid-1980s Buick Electra / Park Avenue | likely |
| '98 Feroci | — | Feroci | No | Confirmed (in game) | 2022 leak | 1st-gen Lexus GS / Toyota Aristo | strong |
| Greta | — | Greta | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '92 Grouse | — | Grouse | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '20 Declasse Impaler | Declasse | Impaler | Yes | Confirmed (in game) | Game only | 10th-gen Chevrolet Impala | likely |
| '80 Declasse Impaler | Declasse | Impaler | Yes | Confirmed (in game) | Game only | 1977-85 Chevrolet Impala (also seen as a donk) | likely |
| '95 Declasse Impaler SZ | Declasse | Impaler SZ | No | Confirmed (Rockstar material) | Screenshots | 1994-96 Chevrolet Impala SS | strong |
| Intruder | — | Intruder | No | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Jugular | — | Jugular | No | Confirmed (in game) | Game only | Audi RS7 (GTA Online Ocelot Jugular lineage) | likely |
| Vapid Lowline | Vapid | Lowline | Yes | Confirmed (in game) | Game only | Facelifted 6th-gen Ford Taurus | strong |
| '71 Parkland | — | Parkland | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Schyster PMP 700 | Schyster | PMP 700 | Yes | Confirmed (Rockstar material) | Trailer 1, Screenshots | 2015-23 Chrysler 300 | strong |
| Primo | — | Primo | No | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Coil Raiden | Coil | Raiden | No | Confirmed (in game) | Game only | Tesla Model S | likely |
| Benefactor Schafter S | Benefactor | Schafter S | Yes | Confirmed (in game) | Game only | Mercedes-Benz E-Class (W211) (per GTA Wiki leak ID) | likely |
| '98 Vapid Stanier | Vapid | Stanier | No | Confirmed (Rockstar material) | Trailer 1, 2022 leak | 1st-gen Ford Crown Victoria / Mercury Grand Marquis | strong |
| Stanier G2 | — | Stanier G2 | Yes | Confirmed (in game) | Game only | 2nd-gen Ford Crown Victoria (nameplate lineage) | likely |
| Dinka Sugoi | Dinka | Sugoi | No | Confirmed (Rockstar material) | Screenshots | Honda Civic Type R (FK8) / Subaru WRX | strong |
| '61 Sungrazer | — | Sungrazer | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Obey Tailgater S | Obey | Tailgater S | No | Confirmed (Rockstar material) | Screenshots | Audi RS3 Sedan (8V) | strong |
| Albany V-STR | Albany | V-STR | No | Confirmed (Rockstar material) | Screenshots | 2016-19 Cadillac CTS-V | strong |
| '85 Woodland | — | Woodland | Yes | Confirmed (in game) | Game only | 1980s wood-panel wagon (Chrysler LeBaron Town & Country suspected) | likely |
| Transient | — | Transient | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |

### Sports (13)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Bravado Banshee | Bravado | Banshee | No | Confirmed (in game) | Game only | Dodge Viper | strong |
| Grotti Carbonizzare | Grotti | Carbonizzare | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Aston Martin V12 Zagato / Ferrari California | strong |
| '88 Pfister Comet | Pfister | Comet | No | Confirmed (Rockstar material) | Trailer 1 | Porsche 911 (964) | strong |
| Pfister Comet S2 | Pfister | Comet S2 | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Porsche 911 Cabriolet (992) | strong |
| Invetero Coquette | Invetero | Coquette | No | Confirmed (Rockstar material) | Trailer 2, West Coast Customs build | Chevrolet Corvette (generation unclear in VI) | likely |
| Invetero Coquette D10 | Invetero | Coquette D10 | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots, 2022 leak | Chevrolet Corvette C8 | strong |
| Pfister Growler | Pfister | Growler | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2 | Porsche 718 Cayman (992 GT3 front cues in VI) | strong |
| Kit Car | — | Kit Car | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '64 Declasse Mamba GT | Declasse | Mamba GT | Yes | Confirmed (in game) | 2022 leak | 1960s Shelby Cobra Daytona-style coupe | likely |
| Pfister Neon | Pfister | Neon | No | Confirmed (Rockstar material) | Screenshots | Porsche Mission E / Taycan | strong |
| Benefactor Schafter V12 | Benefactor | Schafter V12 | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2 | Mercedes-Benz S-Class / E-Class AMG sedan | likely |
| '85 Übermacht Sentinel | Übermacht | Sentinel | No | Confirmed (in game) | Game only | BMW 3 Series (E30) convertible | strong |
| Emperor Sultan | Emperor | Sultan | No | Confirmed (in game) | Game only | Subaru Impreza / Mitsubishi Lancer (badge moved to Emperor in VI) | likely |

### Supercars (9)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| '95 Grotti Cheetah | Grotti | Cheetah | No | Confirmed (Rockstar material) | Trailer 1, Screenshots, Ultimate Edition, West Coast Customs build | Ferrari Testarossa (Ferrari 328 front) | strong |
| Progen Emerus | Progen | Emerus | No | Confirmed (Rockstar material) | Screenshots, West Coast Customs build | McLaren Senna | strong |
| Piccia Furia | Piccia | Furia | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Pininfarina Battista | strong |
| '96 Pegassi Infernus | Pegassi | Infernus | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Lamborghini Diablo | strong |
| Grotti Itali RSX | Grotti | Itali RSX | No | Confirmed (in game) | Game only | Ferrari SF90 Stradale | strong |
| Pegassi Tempesta | Pegassi | Tempesta | No | Confirmed (Rockstar material) | Trailer 2, Screenshots, West Coast Customs build | Lamborghini Huracán (WCC built a police version) | strong |
| Truffade Thrax | Truffade | Thrax | No | Confirmed (Rockstar material) | Screenshots | Bugatti Divo | strong |
| Pegassi Vitello | Pegassi | Vitello | Yes | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | Lamborghini Aventador SV | strong |
| Granforma Zorrusso | Granforma | Zorrusso | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Pagani Huayra / Zonda (badge moved to Granforma in VI) | likely |

### SUVs (23)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Vapid Aleutian | Vapid | Aleutian | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | 4th-gen Ford Expedition | strong |
| Karin Allander | Karin | Allander | Yes | Confirmed (Rockstar material) | Screenshots, 2022 leak | 5th-gen Toyota RAV4 (XA50) | strong |
| Pfister Astron | Pfister | Astron | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | Porsche Macan | strong |
| Gallivanter Baller | Gallivanter | Baller | No | Confirmed (in game) | 2022 leak | Range Rover (2nd-gen Baller lineage) | likely |
| Gallivanter Baller ST-D | Gallivanter | Baller ST-D | No | Confirmed (Rockstar material) | Screenshots | 5th-gen Range Rover (L460) | strong |
| Albany Cavalcade XL | Albany | Cavalcade XL | No | Confirmed (Rockstar material) | Screenshots | 2021-24 Cadillac Escalade | strong |
| '82 Crawler | — | Crawler | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Bravado Dorado | Bravado | Dorado | No | Confirmed (Rockstar material) | Screenshots | 1st-gen Dodge Durango | strong |
| Benefactor Dubsta | Benefactor | Dubsta | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Mercedes-Benz G-Class (AMG G 65 grille in VI) | strong |
| Declasse Granger | Declasse | Granger | No | Confirmed (Rockstar material) | Trailer 2 | Chevrolet Suburban / Tahoe | likely |
| Declasse Granger 3600LX | Declasse | Granger 3600LX | No | Confirmed (Rockstar material) | Trailer 1 | 11th-gen Chevrolet Suburban | strong |
| Gresley XT | — | Gresley XT | Yes | Confirmed (in game) | Game only | Jeep Grand Cherokee (Bravado Gresley lineage) | likely |
| '95 Annis Hellion | Annis | Hellion | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Nissan Patrol (Y60) | strong |
| Buckingham Jubilee | Buckingham | Jubilee | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Rolls-Royce Cullinan | strong |
| Canis Kamacho | Canis | Kamacho | No | Confirmed (in game) | 2022 leak | Jeep Crew Chief 715 / Nukizer concepts | strong |
| Dundreary Landstalker XL | Dundreary | Landstalker XL | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | 4th-gen Lincoln Navigator | strong |
| Canis Mesa | Canis | Mesa | No | Confirmed (in game) | Game only | Jeep Wrangler | likely |
| Montagne | — | Montagne | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Montagne XL | — | Montagne XL | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '70 Vapid Riata | Vapid | Riata | Yes | Confirmed (in game) | 2022 leak | 1st-gen Ford Bronco (nameplate lineage) | likely |
| Übermacht Rebla GTS | Übermacht | Rebla GTS | No | Confirmed (in game) | 2022 leak | BMW X5 (G05) | strong |
| Pegassi Toros | Pegassi | Toros | No | Confirmed (Rockstar material) | Screenshots, 2022 leak | Lamborghini Urus | strong |
| Benefactor XLS | Benefactor | XLS | No | Confirmed (in game) | 2022 leak | Mercedes-Benz GLS 63 AMG (X166) | strong |

### Vans (14)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Brute Boxville | Brute | Boxville | No | Confirmed (in game) | Game only | Grumman Olson step van | likely |
| '98 Declasse Burrito | Declasse | Burrito | No | Confirmed (in game) | Game only | Chevrolet / GMC G-Series van | likely |
| '78 Zirconium Journey | Zirconium | Journey | No | Confirmed (in game) | Game only | Late-1970s Class C motorhome | likely |
| '83 Moocher | — | Moocher | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Bravado Rumpo | Bravado | Rumpo | No | Confirmed (in game) | Game only | Ford Transit / Ram ProMaster-style van | likely |
| Shifter | — | Shifter | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Shuttle | — | Shuttle | Yes | Confirmed (in game) | Game only | Mercedes-Benz Sprinter-style passenger van | likely |
| Sojourn | — | Sojourn | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Vapid Speedo | Vapid | Speedo | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | 2006-10 Chevrolet Express / Ford E-Series | strong |
| Spritz | — | Spritz | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| '95 Trotter | — | Trotter | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Karin Vivanite | Karin | Vivanite | No | Confirmed (in game) | Game only | 4th-gen Toyota Sienna XSE | strong |
| '74 Vapid Youga | Vapid | Youga | No | Confirmed (Rockstar material) | Trailer 1 | 1969-74 Ford Econoline | strong |
| '79 Youga XL | — | Youga XL | Yes | Confirmed (in game) | Game only | Late-1970s Ford Econoline (nameplate lineage) | likely |

## Bikes

### Motorcycles & Bicycles (29)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Aerobike | — | Aerobike | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Principe Alvino V1 | Principe | Alvino V1 | Yes | Confirmed (Rockstar material) | Screenshots | Ducati Panigale V2 | strong |
| Aphid | — | Aphid | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| LCC Avarus | LCC | Avarus | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | Orange County Choppers custom | strong |
| BMX | — | BMX | No | Confirmed (in game) | Game only | Generic BMX bicycle | likely |
| Maibatsu Boomazoom | Maibatsu | Boomazoom | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Nagasaki Carbon RS | Nagasaki | Carbon RS | No | Confirmed (Rockstar material) | Trailer 1 | Ducati 1199 / EBR 1190RS | strong |
| '72 Western Cliffhanger | Western | Cliffhanger | No | Confirmed (in game) | Game only | Harley-Davidson XR-750 | strong |
| Crusher | — | Crusher | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Cruiser | — | Cruiser | No | Confirmed (in game) | Game only | Beach cruiser bicycle | likely |
| Dinka Double-T | Dinka | Double-T | No | Confirmed (Rockstar material) | Trailer 1 | Honda CBR1000RR (SC59) / Ducati Desmosedici RR | strong |
| '72 Dinka Enduro | Dinka | Enduro | No | Confirmed (Rockstar material) | Ultimate Edition | 1970s Honda XL-series trail bike (Ultimate Edition camo bike) | likely |
| Erode | — | Erode | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Pegassi Esskey | Pegassi | Esskey | No | Confirmed (in game) | Game only | Ducati Scrambler | likely |
| FAN-E | — | FAN-E | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Pegassi FCR 1000 | Pegassi | FCR 1000 | No | Confirmed (in game) | Game only | BMW R nineT café racer | likely |
| Principe Lectro | Principe | Lectro | No | Confirmed (Rockstar material) | Screenshots | Ducati Streetfighter S | strong |
| Lombike | — | Lombike | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Maibatsu Manchez | Maibatsu | Manchez | No | Confirmed (Rockstar material) | Screenshots | KTM EXC enduro | likely |
| Western Nightblade | Western | Nightblade | No | Confirmed (in game) | 2022 leak | Harley-Davidson V-Rod | likely |
| Nimbe | — | Nimbe | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Ragno | — | Ragno | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Maibatsu Sanchez | Maibatsu | Sanchez | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Honda CRF / Yamaha YZ motocross bike | likely |
| Scorcher | — | Scorcher | No | Confirmed (in game) | Trailer 1, 2022 leak | Mountain bike | likely |
| SFB 1000 | — | SFB 1000 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Sovereign 107 | — | Sovereign 107 | Yes | Confirmed (in game) | Game only | Harley-Davidson touring bike (Milwaukee-Eight 107 name) | likely |
| Nagasaki Street Blazer | Nagasaki | Street Blazer | No | Confirmed (Rockstar material) | Trailer 1, 2022 leak | Yamaha Banshee-style ATV | likely |
| Dinka Verus | Dinka | Verus | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Honda TRX ATV | strong |
| Western Zombie Bobber | Western | Zombie Bobber | No | Confirmed (in game) | Game only | Custom bobber | likely |

## Watercraft

### Boats (28)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| 700 GT | — | 700 GT | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Airgator | — | Airgator | Yes | Confirmed (in game) | Game only | Panther-style airboat | likely |
| Azure | — | Azure | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| 500 | — | 500 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Bombora | — | Bombora | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Calder | — | Calder | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Clarion | — | Clarion | Yes | Confirmed (Rockstar material) | Trailer 1, Screenshots | Not yet identified | unidentified |
| Como | — | Como | Yes | Confirmed (in game) | Game only | Riva-style runabout (name lineage) | likely |
| Cretacean | — | Cretacean | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Dibnah | — | Dibnah | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Flatdeck | — | Flatdeck | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Fortune | — | Fortune | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Hemming | — | Hemming | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Hydroblast | — | Hydroblast | Yes | Confirmed (in game) | Game only | Sea-Doo RXT-X 300-style jet ski | likely |
| Crest Kayak | Crest | Kayak | Yes | Confirmed (Rockstar material) | Ultimate Edition | Sit-on-top kayak | likely |
| L20S | — | L20S | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| L35P | — | L35P | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Dinka Marquis | Dinka | Marquis | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | Sailing yacht | likely |
| Nepa | — | Nepa | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Pontoon | — | Pontoon | Yes | Confirmed (in game) | Game only | Pontoon boat | likely |
| Rhode | — | Rhode | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Sea Enchantress | — | Sea Enchantress | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Sedna | — | Sedna | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Shasa | — | Shasa | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Shitzu Squalo | Shitzu | Squalo | No | Confirmed (Rockstar material) | Ultimate Edition | Offshore speedboat (Ultimate Edition livery) | likely |
| Tao | — | Tao | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Torlan | — | Torlan | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Yakuruna | — | Yakuruna | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |

## Aircraft

### Planes & Helicopters (17)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Bottcher 015A | Bottcher | 015A | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Bottcher 020 | Bottcher | 020 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Lapwing 300-H | Lapwing | 300-H | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Decker Crake | Decker | Crake | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Mammoth Dodo | Mammoth | Dodo | No | Confirmed (in game) | Game only | Cessna 206 floatplane | likely |
| Meteor Duster | Meteor | Duster | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Boeing-Stearman biplane crop duster | likely |
| Lapwing Mallard | Lapwing | Mallard | No | Confirmed (Rockstar material) | Screenshots | Zivko Edge 540 / Extra EA-300 | strong |
| Lapwing Mammatus | Lapwing | Mammatus | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | Cessna 172 / 177 / 182 | strong |
| Pussycat Mammatus | Pussycat | Mammatus | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | Cessna 172 (Pussycat livery) | strong |
| Buckingham Maverick | Buckingham | Maverick | No | Confirmed (in game) | Game only | Bell 206 JetRanger | likely |
| Lapwing Nimbus | Lapwing | Nimbus | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Cessna Citation Longitude | strong |
| Nagasaki Sea Sparrow | Nagasaki | Sea Sparrow | No | Confirmed (in game) | Game only | Robinson R44 floats | likely |
| Buckingham Shamal | Buckingham | Shamal | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Learjet business jet | likely |
| Lapwing Streamer 216-C | Lapwing | Streamer 216-C | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Buckingham SuperVolito | Buckingham | SuperVolito | No | Confirmed (Rockstar material) | Trailer 1 | Eurocopter EC145 | strong |
| Buckingham Swift | Buckingham | Swift | No | Confirmed (Rockstar material) | Screenshots | AgustaWestland AW109 Grand | strong |
| Buckingham Volatus | Buckingham | Volatus | No | Confirmed (Rockstar material) | Screenshots | Airbus H160 / Eurocopter EC155 | strong |

## Service vehicles

### Trucks (12)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| '97 Interstate Benson | Interstate | Benson | No | Confirmed (in game) | Game only | International box truck | likely |
| Cartright Biff | Cartright | Biff | No | Confirmed (in game) | 2022 leak | Kenworth T300 | strong |
| Declasse D7700 | Declasse | D7700 | Yes | Confirmed (in game) | Game only | Chevrolet Kodiak / C7500 medium-duty truck (name lineage) | likely |
| Vapid Guardian TX2 | Vapid | Guardian TX2 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Cartright Hauler | Cartright | Hauler | No | Confirmed (in game) | Game only | Kenworth K100 / Peterbilt cab-over | strong |
| Maibatsu Iota | Maibatsu | Iota | Yes | Confirmed (in game) | Game only | Isuzu Elf / N-Series (per GTA Wiki trailer ID) | likely |
| JoBuilt MB2-10 | JoBuilt | MB2-10 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Maibatsu Mule | Maibatsu | Mule | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Mitsubishi Fuso Canter-style box truck | likely |
| MTL Packer | MTL | Packer | No | Confirmed (Rockstar material) | Trailer 1, Trailer 2, Screenshots | Kenworth / Peterbilt car hauler tractor | likely |
| 1776 Phantom | 1776 | Phantom | No | Confirmed (Rockstar material) | Screenshots | Peterbilt 379-style long-nose tractor | likely |
| '81 JoBuilt Phantom Custom | JoBuilt | Phantom Custom | No | Confirmed (Rockstar material) | Trailer 1, Screenshots | Customized Peterbilt 359-style tractor | likely |
| JoBuilt Rubble | JoBuilt | Rubble | No | Confirmed (Rockstar material) | Trailer 1 | Mack Granite dump truck | likely |

### Utility (9)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| HVY Airtug | HVY | Airtug | No | Confirmed (in game) | Game only | Airport baggage tug | likely |
| Maibatsu Caddy | Maibatsu | Caddy | No | Confirmed (Rockstar material) | Trailer 1, 2022 leak | Golf cart | likely |
| '82 Maibatsu Caddy | Maibatsu | Caddy | No | Confirmed (Rockstar material) | Trailer 1, 2022 leak | 1980s golf cart | likely |
| '32 Vapid Golfer | Vapid | Golfer | Yes | Confirmed (in game) | Game only | Golf cart styled as a 1932 Ford | likely |
| Lifta | — | Lifta | No | Confirmed (in game) | Game only | Forklift | likely |
| Brute Ripley | Brute | Ripley | No | Confirmed (in game) | Game only | SCHOPF pushback tractor | strong |
| Brute Taco Van | Brute | Taco Van | No | Confirmed (in game) | Game only | Food truck on a step-van chassis | likely |
| TH42 Telehandler | — | TH42 Telehandler | Yes | Confirmed (in game) | Game only | JCB / Caterpillar telehandler | likely |
| '80 Interstate Yankee | Interstate | Yankee | No | Confirmed (in game) | Game only | International / GMC tow truck | likely |

### Emergency (7)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Declasse Ambulance | Declasse | Ambulance | No | Confirmed (in game) | Game only | Chevrolet-based Type III ambulance | likely |
| Interstate Ambulance | Interstate | Ambulance | No | Confirmed (in game) | Game only | International-based Type I ambulance | likely |
| Hauners Brigade | Hauners | Brigade | Yes | Confirmed (in game) | Game only | Fire department truck | likely |
| Dingus Garda | Dingus | Garda | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Brute Police Riot | Brute | Police Riot | No | Confirmed (Rockstar material) | Trailer 2, Screenshots | International 4700 armored truck | strong |
| MTL Pumper | MTL | Pumper | Yes | Confirmed (in game) | Game only | Fire engine pumper | likely |
| '99 Interstate Stockade | Interstate | Stockade | No | Confirmed (Rockstar material) | Trailer 1 | International 4700 armored cash truck | strong |

### Military (8)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Hauners APC | Hauners | APC | No | Confirmed (Rockstar material) | Screenshots | BRDM-2 / wheeled APC | likely |
| Bottcher Buzzard | Bottcher | Buzzard | No | Confirmed (in game) | 2022 leak | MD 500 Defender / Little Bird | likely |
| Hauners Cargobob | Hauners | Cargobob | No | Confirmed (in game) | Game only | Boeing CH-46 / CH-47 tandem rotor | likely |
| Hauners P-996 LAZER | Hauners | P-996 LAZER | No | Confirmed (Rockstar material) | Screenshots | F-16C Fighting Falcon | strong |
| '92 Mammoth Patriot | Mammoth | Patriot | No | Confirmed (in game) | Game only | Hummer H1 | strong |
| Hauners Rhino Tank | Hauners | Rhino Tank | No | Confirmed (in game) | Game only | M1 Abrams | likely |
| Hauners Ridgway | Hauners | Ridgway | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |
| Buckingham Valkyrie | Buckingham | Valkyrie | No | Confirmed (Rockstar material) | Screenshots | Bell UH-1Y Venom | strong |

### Industrial (6)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Brute B3000 Excavator | Brute | B3000 Excavator | Yes | Confirmed (in game) | Game only | Tracked excavator | likely |
| HVY Bulldozer | HVY | Bulldozer | No | Confirmed (in game) | Game only | Caterpillar D-series dozer | likely |
| MTL CR5013 | MTL | CR5013 | Yes | Confirmed (in game) | Game only | Mobile crane | likely |
| HVY Dump | HVY | Dump | No | Confirmed (in game) | Game only | Caterpillar 797-class haul truck | strong |
| '99 Jack Sheepe Fieldmaster | Jack Sheepe | Fieldmaster | No | Confirmed (Rockstar material) | Screenshots | John Deere tractor | likely |
| Stanley Furrow TC 2350 | Stanley | Furrow TC 2350 | Yes | Confirmed (in game) | Game only | Farm tractor | likely |

### Transport (6)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Whiffler Airport Bus | Whiffler | Airport Bus | No | Confirmed (in game) | Game only | Rental-car shuttle bus | likely |
| Whiffler Bus | Whiffler | Bus | No | Confirmed (in game) | Game only | New Flyer Xcelsior transit bus | likely |
| Whiffler Dashound | Whiffler | Dashound | No | Confirmed (in game) | Game only | MCI Renaissance E-series coach | strong |
| Brute Rental Bus | Brute | Rental Bus | Yes | Confirmed (in game) | Game only | Cutaway shuttle bus | likely |
| Hulls Seacab | Hulls | Seacab | Yes | Confirmed (in game) | Game only | Water taxi | likely |
| Vapid Taxi | Vapid | Taxi | No | Confirmed (Rockstar material) | Screenshots | Ford Crown Victoria / Taurus taxi | likely |

## Other vehicles

### Trains (6)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| AML 205 | — | AML 205 | Yes | Confirmed (in game) | Game only | GE Genesis-style passenger locomotive | likely |
| AML C2 | — | AML C2 | Yes | Confirmed (in game) | Game only | Amtrak Viewliner-style car | likely |
| Freight Train | — | Freight Train | No | Confirmed (Rockstar material) | Screenshots | EMD GP38-2 | strong |
| Freight Car | — | Freight Car | No | Confirmed (in game) | Game only | Freight rolling stock | likely |
| Metrotrain | — | Metrotrain | No | Confirmed (in game) | Game only | Siemens P2000 / Hitachi Rail metro | likely |
| TR5000 | — | TR5000 | Yes | Confirmed (in game) | Game only | Not yet identified | unidentified |

### Miscellaneous (3)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Inflatable Flamingo | — | Inflatable Flamingo | Yes | Confirmed (in game) | Game only | Pool float | likely |
| Inflatable Tow Ring | — | Inflatable Tow Ring | Yes | Confirmed (in game) | Game only | Towable tube | likely |
| Obey Wheelchair | Obey | Wheelchair | Yes | Confirmed (in game) | Game only | Power wheelchair | likely |

## Speculative: seen in the 2022 leak, not in the launch game

### Leak only (21)

| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |
|---|---|---|---|---|---|---|---|
| Alpha | — | Alpha | No | Speculative (leak only) | 2022 leak | Mercedes-Benz C-Class coupe (GTA V Albany Alpha lineage) | likely |
| Locust | — | Locust | No | Speculative (leak only) | 2022 leak | Lotus Exige | likely |
| Schafter LWB | — | Schafter LWB | No | Speculative (leak only) | 2022 leak | Mercedes-Benz S-Class long-wheelbase | likely |
| Sabre Turbo | — | Sabre Turbo | No | Speculative (leak only) | 2022 leak | Chevrolet Chevelle / Buick GSX | likely |
| Ingot | — | Ingot | No | Speculative (leak only) | 2022 leak | Volvo 240 wagon | likely |
| Regina | — | Regina | No | Speculative (leak only) | 2022 leak | Chevrolet Caprice wagon | likely |
| Novak | — | Novak | No | Speculative (leak only) | 2022 leak | Lexus UX / Toyota C-HR | likely |
| Sadler | — | Sadler | No | Speculative (leak only) | 2022 leak | Chevrolet / GMC 1500 pickup | likely |
| Camper | — | Camper | No | Speculative (leak only) | 2022 leak | Dodge / Ford camper van | likely |
| Minivan | — | Minivan | No | Speculative (leak only) | 2022 leak | Dodge Caravan / Chrysler Town & Country | likely |
| Moonbeam | — | Moonbeam | No | Speculative (leak only) | 2022 leak | Chevrolet Astro / GMC Safari | likely |
| Rumpo Custom | — | Rumpo Custom | No | Speculative (leak only) | 2022 leak | Lifted Ford Transit | likely |
| Utility Truck | — | Utility Truck | No | Speculative (leak only) | 2022 leak | Toyota Tundra service body (Contender-based) | likely |
| Mixer | — | Mixer | No | Speculative (leak only) | 2022 leak | 4-axle concrete mixer | likely |
| Reefer | — | Reefer | No | Speculative (leak only) | 2022 leak | Fishing trawler | likely |
| Sheriff SUV | — | Sheriff SUV | No | Speculative (leak only) | 2022 leak | Police-spec full-size SUV | likely |
| DF8-90 | — | DF8-90 | No | Speculative (leak only) | 2022 leak | 1980s Mercedes-Benz 190E (GTA IV Fathom lineage) | likely |
| Willard Station wagon | Willard | Station wagon | Yes | Speculative (leak only) | 2022 leak | Buick Roadmaster Estate-style wagon | likely |
| 6x6 conversion van | — | 6x6 conversion van | Yes | Speculative (leak only) | 2022 leak | 6x6 van conversion | unidentified |
| SERA minivan | — | SERA minivan | Yes | Speculative (leak only) | 2022 leak | Not yet identified | unidentified |
| VCIA train | — | VCIA train | Yes | Speculative (leak only) | 2022 leak | Airport people mover | likely |

