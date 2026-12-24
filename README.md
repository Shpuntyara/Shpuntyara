<div align="center">
<a href="https://wowarcana.com/"><img src="art/harvest.svg" width="100%" align="middle" alt="Shpuntyara • Gildra / WowArcana"></a><br>
</div>

I build gear optimization engines, combat calculation systems, backend services and deployment infrastructure for World of Warcraft.

## Projects

<div align="center">
<a href="https://github.com/Gildra-Foundation/Vidarr"><img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/a4c5cc9c6f70d8dc5cd1fa127765ac97d28f9912/art/vidarr.svg" width="100%" align="middle" alt="Vidarr · World of Warcraft gear optimizer for Retail and Forever"></a>
</div>

- **[Vidarr](https://github.com/Gildra-Foundation/Vidarr)** — budget-aware gear optimization and combat calculation engine for Retail and Forever.
- **[Gildra / WowArcana](https://wowarcana.com/)** — gaming portal with auction data, gear planning and combat analysis. [Repository](https://github.com/Gildra-Foundation/Gildra).
- **[Infrastructure](https://github.com/Gildra-Foundation/Server)** — server infrastructure and deployment automation.

## Engineering results

- **Budget-aware search:** a documented test with 236,858 auction listings visited 72 builds and scored 48 for damage and value. [Report](https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-closeout.md).
- **Combat result reuse:** eliminated 3,032 simulated fights per search in a fixed Forever benchmark; all 20 test runs matched the reference recommendations. [Benchmark](https://github.com/Gildra-Foundation/Vidarr/blob/main/docs/reports/auction-combat/2026-12-20-prune-forever.md) · [Equivalence rules](https://github.com/Gildra-Foundation/Vidarr/blob/main/scripts/auction-combat/prune/certificate.md).

## Tech stack

<div align="center">
<img src="https://raw.githubusercontent.com/Shpuntyara/Shpuntyara/b8fa53c08e6e95015d0b8eca31d2a35de6e6641e/art/gear/standards.svg" width="100%" align="middle" alt="Arsenal — Rust, Go, Python, TypeScript, PostgreSQL, Docker, Linux and CI/CD">
</div>
