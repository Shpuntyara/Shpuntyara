[![Shpuntyara • Gildra / WowArcana](art/harvest.svg)](https://wowarcana.com/)

<p align="center"><b>I build gear optimizers for World of Warcraft.</b><br>I work on combat simulation, backend services and deployment automation.</p>

<p align="center"><a href="https://wowarcana.com/wow/auction"><img width="49%" src="art/sun-crown.svg" alt="Open the Retail auction"></a> <a href="https://wowarcana.com/wow/forever/auction"><img width="49%" src="art/soulglass.svg" alt="Open the Forever auction"></a></p>

[![Engine room](art/foundry.svg)](https://github.com/Gildra-Foundation/Gildra)

<p align="center"><a href="https://github.com/Gildra-Foundation/Gildra"><b>Gildra</b></a>　·　<a href="https://github.com/Gildra-Foundation/Server"><b>Infrastructure</b></a>　·　<a href="https://github.com/Manacost-Labs/devops-skill"><b>DevOps</b></a></p>

[![My commits on Gildra dev over the last 90 complete days, including merges](art/chronicle.svg)](https://github.com/Gildra-Foundation/Gildra/commits/dev/)

[![A Fury warrior and 236,858 listings feed a budget-aware search. The engine visits 72 builds and scores 48 for damage and value.](art/search.svg)](https://github.com/Gildra-Foundation/Gildra/blob/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/docs/reports/auction-combat/2026-12-20-prune-closeout.md)

The quick search compares affordable builds. It ranks the ones it tested by **total damage** and **damage gained per gold**. It can miss combinations outside that shortlist.

<details>
<summary><b>Inspect a build</b> · Fury Warrior, 10,000 gold</summary>

A real Forever auction snapshot. The warrior starts at **415.39 DPS** with an empty neck slot. The same quick search gives two answers.

**Highest DPS** · 421.11 DPS for 29g 99s 99c<br>
Vermilion Necklace of Strength

**Best gain per gold** · 417.91 DPS for 3g 22s 98c<br>
Quicksilver Pendant of Strength and Engraved Pauldrons of Strength

The second build gives **4.1× more damage gain per gold**. The first deals 3.20 more DPS overall.

[See the measurements](https://github.com/Gildra-Foundation/Gildra/blob/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/docs/reports/auction-combat/2026-12-20-prune-closeout.md)

</details>

[![Reusing fights for equivalent necklaces saved 3,032 fights per search in a fixed Forever test](art/performance.svg)](https://github.com/Gildra-Foundation/Gildra/blob/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/docs/reports/auction-combat/2026-12-20-prune-forever.md)

[Benchmark details](https://github.com/Gildra-Foundation/Gildra/blob/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/docs/reports/auction-combat/2026-12-20-prune-forever.md) · [When two items can share a simulation](https://github.com/Gildra-Foundation/Gildra/blob/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/scripts/auction-combat/prune/certificate.md)

![Arsenal — Rust, Go, Python, TypeScript, PostgreSQL, Docker, Linux and CI/CD](art/arsenal.svg)

### From the forge

| Selected work · 20 Dec 2026 | What changed |
| --- | --- |
| [DEV verification](https://github.com/Gildra-Foundation/Gildra/commit/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a) | Checked that both recommendations survived the upgrade. |
| [Import recovery](https://github.com/Gildra-Foundation/Gildra/commit/4dbc65971e5ac72ec2bae669e6ec33c58ea3f0a2) | Restored interrupted imports against the intended catalog build. |
| [Combat benchmarks](https://github.com/Gildra-Foundation/Gildra/commit/8407757d2a1d168c110e61701c9d97ba900ce3ca) | Compared cold and prepared searches across 20 runs. |
| [Retail calibration](https://github.com/Gildra-Foundation/Gildra/commit/0671c2acf1b076fc114bff828f9176e90cd996c7) | Let a search join an identical calculation already running for the same player. |
| [Production release](https://github.com/Gildra-Foundation/Gildra/commit/c1a3f1c4a3e8726644439eaf6b5df131668d85f6) | Shipped the Rust selection engine for Retail and Forever. |

<details>
<summary><b>Commit log</b> · Dev, prod and Windows</summary>

[My work on dev](https://github.com/Gildra-Foundation/Gildra/commits/dev/?author=Shpuntyara) · [My work on master](https://github.com/Gildra-Foundation/Gildra/commits/master/?author=Shpuntyara)

[Development](https://github.com/Gildra-Foundation/Gildra/commits/dev/) · [Production](https://github.com/Gildra-Foundation/Gildra/commits/master/) · [Windows app](https://github.com/Gildra-Foundation/Gildra/commits/desktop/gear-planner-windows/)

</details>

<details>
<summary>Archived experiments and branches</summary>

[All branches](https://github.com/Gildra-Foundation/Gildra/branches/all) · [All tags](https://github.com/Gildra-Foundation/Gildra/tags)

- [Code cleanup](https://github.com/Gildra-Foundation/Gildra/commits/9d808ca0e13025223012aa381eb921866048fe1c/)
- [Windows launcher preview](https://github.com/Gildra-Foundation/Gildra/commits/ebda2f7bd301466c9d551a5bf2959a772a79db51/)
- [Combat pruning](https://github.com/Gildra-Foundation/Gildra/commits/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/)
- [Combat result reuse](https://github.com/Gildra-Foundation/Gildra/commits/3b5d01d4facb64517a61b8390775085902a44730/)
- [Simulator performance](https://github.com/Gildra-Foundation/Gildra/commits/af35b95e9cac112a2e3baea600607e03a919822d/)
- [Rotation experiments](https://github.com/Gildra-Foundation/Gildra/commits/e8c7523d34e5c2c466e17e1a8aca1cf332635052/)
- [Import validation](https://github.com/Gildra-Foundation/Gildra/commits/57e20cd243f4e33d7bd74055396eb2b8113c901f/)
- [WowArcana console](https://github.com/Gildra-Foundation/Gildra/commits/388bdc66cd7b2638f78d73f95299c862beaf49f8/)

</details>

![Every calculation is a battle. Every upgrade is a victory.](art/epilogue.svg)
