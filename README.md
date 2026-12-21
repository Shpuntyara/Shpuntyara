<div align="center">
<a href="https://wowarcana.com/"><img src="art/harvest.svg" width="100%" align="middle" alt="Shpuntyara • Gildra / WowArcana"></a><br>
<img src="art/ui/gearcraft.svg" width="100%" align="middle" alt="I build gear optimizers for World of Warcraft. Combat simulation, backend services and deployment automation.">
</div>

## [Vidarr](https://github.com/Gildra-Foundation/Vidarr) · My solo project

I’m Daniel. I build the gear optimizer behind Gildra’s World of Warcraft tools. With Vidarr, I can run the search locally and test what happens when a player changes gear, rotation or budget.

[![Vidarr · A Fury Warrior search scored 48 builds. The highest damage was 421.11 DPS and the best value delivered 417.91 DPS.](art/vidarr.svg)](https://github.com/Gildra-Foundation/Vidarr)

**Would you spend another 26 gold for 3.2 DPS?** In one Forever auction snapshot, my optimizer found a 417.91 DPS build for 3.23 gold. The highest damage it found cost almost 30 gold. I show both so the player can decide.

[Explore Vidarr](https://github.com/Gildra-Foundation/Vidarr) · [Rust search engine](https://github.com/Gildra-Foundation/Vidarr/tree/main/packages/gear-core) · [Benchmark report](https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-closeout.md) · [Recent work](https://github.com/Gildra-Foundation/Vidarr/commits/main/)

## How the search works

I’m working on reducing the number of fights we need to simulate. For example, two necklaces can have the same effect in combat and very different prices. When I can prove they behave identically for the current character, I can reuse the fight results and still price each item separately.

<div align="center">
<a href="https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-closeout.md"><img src="art/search.svg?v=stormwind3" width="100%" align="middle" alt="A Fury warrior and 236,858 listings feed a budget-aware search. The engine visits 72 builds and scores 48 for damage and value."></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/inspect.svg" width="100%" align="middle" alt="Fury Warrior · Inspect a build"><br>
<a href="https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-closeout.md"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/compare.svg" width="100%" align="middle" alt="Quick search tests a shortlist. Starting at 415.39 DPS, the Vermilion Necklace gives 421.11 DPS. The Quicksilver Pendant and Engraved Pauldrons give 417.91 DPS and 4.1 times the gain per gold. View measurements."></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<a href="https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-forever.md"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/e5a6f6ad034dec88fbfedd17178a050f002080a6/art/gear/combat.svg" width="100%" align="middle" alt="Reusing fights for equivalent necklaces saved 3,032 fights per search in a fixed Forever test"></a><br>
<a href="https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-forever.md"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/bench.svg" width="48%" alt="Benchmark details"></a> <a href="https://github.com/Gildra-Foundation/Vidarr/blob/main/scripts/auction-combat/prune/certificate.md"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/rules.svg" width="48%" alt="When two items can share a simulation"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

## Gildra · Tools and infrastructure

<div align="center">
<a href="https://wowarcana.com/wow/auction"><img align="middle" width="48%" src="art/sun-crown.svg" alt="Open the Retail auction"></a> <a href="https://wowarcana.com/wow/forever/auction"><img align="middle" width="48%" src="art/soulglass.svg" alt="Open the Forever auction"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<a href="https://github.com/Gildra-Foundation/Gildra"><img src="art/foundry.svg" width="100%" align="middle" alt="Engine room"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra"><img align="middle" src="art/ui/auction.svg" width="31%" alt="Gildra"></a> <a href="https://github.com/Gildra-Foundation/Server"><img align="middle" src="art/ui/deeprun.svg" width="31%" alt="Infrastructure"></a> <a href="https://github.com/Manacost-Labs/devops-skill"><img align="middle" src="art/ui/maintenance.svg" width="31%" alt="DevOps"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/standards.svg" width="100%" align="middle" alt="Arsenal — Rust, Go, Python, TypeScript, PostgreSQL, Docker, Linux and CI/CD">
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<a href="https://github.com/Gildra-Foundation/Gildra/commits/dev/"><img src="art/chronicle.svg?v=caverns3" width="100%" align="middle" alt="My commits on Gildra dev over the last 90 complete days, including merges"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<details>
<summary><strong>Gildra development archive</strong> · Selected commits, releases and experiments</summary>

<div align="center">
<img src="art/ui/anduin.svg?v=spacing2" width="100%" align="middle" alt="Anduin Wrynn · From the forge · Selected commits, 20 December 2026"><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commit/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/entry0.svg" width="94%" align="middle" alt="DEV verification — Checked that both recommendations survived the upgrade."></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commit/4dbc65971e5ac72ec2bae669e6ec33c58ea3f0a2"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/e6bcfdbab1ed97334e7ed53fd0393cc379073f7b/art/cards/entry1.svg" width="94%" align="middle" alt="Import recovery — Restored interrupted imports against the intended catalog build."></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commit/8407757d2a1d168c110e61701c9d97ba900ce3ca"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/entry2.svg" width="94%" align="middle" alt="Combat benchmarks — Compared cold and prepared searches across 20 runs."></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commit/0671c2acf1b076fc114bff828f9176e90cd996c7"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/entry3.svg" width="94%" align="middle" alt="Retail calibration — Let a search join an identical calculation already running for the same player."></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commit/c1a3f1c4a3e8726644439eaf6b5df131668d85f6"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/entry4.svg" width="94%" align="middle" alt="Production release — Shipped the Rust selection engine for Retail and Forever."></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<img src="art/ui/illidan.svg?v=spacing2" width="100%" align="middle" alt="Illidan Stormrage · Commit log"><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/dev/?author=Shpuntyara"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/mydev.svg" width="48%" alt="My work on dev"></a> <a href="https://github.com/Gildra-Foundation/Gildra/commits/master/?author=Shpuntyara"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/myprod.svg" width="48%" alt="My work on master"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/dev/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/dev.svg" width="31%" alt="Development"></a> <a href="https://github.com/Gildra-Foundation/Gildra/commits/master/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/prod.svg" width="31%" alt="Production"></a> <a href="https://github.com/Gildra-Foundation/Gildra/commits/desktop/gear-planner-windows/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/windows.svg" width="31%" alt="Windows app"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

<div align="center">
<img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/archive.svg" width="100%" align="middle" alt="Archive · Branches and tags"><br>
<a href="https://github.com/Gildra-Foundation/Gildra/branches/all"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/branches.svg" width="46%" alt="All branches"></a>　<a href="https://github.com/Gildra-Foundation/Gildra/tags"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/tags.svg" width="46%" alt="All tags"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/9d808ca0e13025223012aa381eb921866048fe1c/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/cleanup.svg" width="46%" alt="Code cleanup"></a>　<a href="https://github.com/Gildra-Foundation/Gildra/commits/ebda2f7bd301466c9d551a5bf2959a772a79db51/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/launcher.svg" width="46%" alt="Windows launcher preview"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/c7f70e47e71ecffb0ab7ee9992a6cc5836bf288a/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/prune.svg" width="46%" alt="Combat pruning"></a>　<a href="https://github.com/Gildra-Foundation/Gildra/commits/3b5d01d4facb64517a61b8390775085902a44730/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/reuse.svg" width="46%" alt="Combat result reuse"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/af35b95e9cac112a2e3baea600607e03a919822d/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/speed.svg" width="46%" alt="Simulator performance"></a>　<a href="https://github.com/Gildra-Foundation/Gildra/commits/e8c7523d34e5c2c466e17e1a8aca1cf332635052/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/e6bcfdbab1ed97334e7ed53fd0393cc379073f7b/art/cards/rotation.svg" width="46%" alt="Rotation experiments"></a><br>
<a href="https://github.com/Gildra-Foundation/Gildra/commits/57e20cd243f4e33d7bd74055396eb2b8113c901f/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/e6bcfdbab1ed97334e7ed53fd0393cc379073f7b/art/cards/validation.svg" width="46%" alt="Import validation"></a>　<a href="https://github.com/Gildra-Foundation/Gildra/commits/388bdc66cd7b2638f78d73f95299c862beaf49f8/"><img align="middle" src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/1de6ed2320eccc79078f8d812491b8d971c74766/art/cards/console.svg" width="46%" alt="WowArcana console"></a>
<br><a><img src="art/ui/rule.svg?v=spacing2" width="100%" align="middle" alt=""></a></div>

</details>

<div align="center">
<img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/308426109595fa799abb56e049b73adab3adbf14/art/archive/epilogue.svg" width="100%" align="middle" alt="Every calculation is a battle. Every upgrade is a victory.">
</div>
