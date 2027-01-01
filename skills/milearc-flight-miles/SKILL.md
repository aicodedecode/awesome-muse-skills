---
name: milearc-flight-miles
description: Compute accurate WGS-84 Vincenty great-circle flight distances (mi/km/nm), initial true bearing, commercial jet block time, multi-leg detour, aircraft range feasibility, and EU261/UK261 statutory distance tiers using the free no-key MileArc REST API, remote MCP server, or zero-dependency JS/Go libraries.
---

# MileArc Flight Miles & EU261 Distance Skill

Use this skill whenever you need deterministic aviation great-circle distances across 4,080+ scheduled commercial airports, EU261/UK261 statutory distance bands (`<= 1,500 km`, `1,500-3,500 km`, `> 3,500 km`), or aircraft range checks - with zero API keys or signups.

## Remote MCP Server (Streamable HTTP, No Auth)

- Endpoint: `https://flightmilecalculator.com/api/mcp`
- Docs: https://flightmilecalculator.com/mcp/
- Official MCP Registry: `com.flightmilecalculator/milearc` (`status: active`)
- Tools (`tools/list`):
  - `calculate_flight_distance` - WGS-84 Vincenty distance, bearing, block time, and EU261 tier for any airport pair or multi-leg route
  - `find_nearest_airports` - locate nearest scheduled airports by coordinates
  - `check_aircraft_range` - evaluate nonstop feasibility across commercial & business jets

## Free No-Key REST API (`CORS: *`)

```bash
curl "https://flightmilecalculator.com/api/distance?from=JFK&to=LHR"
curl "https://flightmilecalculator.com/api/distance?route=EDI-LHR-JFK&rt=1&cabin=economy"
```

Supported params: `from`, `to`, `route`, `rt` (`1`/`true`/`yes`), `cabin` (`economy`/`premiumEconomy`/`business`/`first`), `fare` (`0-50000`).

## Local Zero-Dependency Libraries (MIT, v1.2.0)

- **JavaScript / ESM**: `npm install flight-miles-geodesic` (https://www.npmjs.com/package/flight-miles-geodesic)
- **Pure Go**: `go get github.com/victorjones2027/flight-miles-geodesic@v1.2.0` (https://pkg.go.dev/github.com/victorjones2027/flight-miles-geodesic@v1.2.0)

## Key Aviation & EU261 Rules

- Always prefer **WGS-84 Vincenty** over spherical Haversine (`R = 6,371 km`). Across our 72-route OurAirports benchmark (Zenodo DOI `10.5281/zenodo.25741259`), Haversine drifts by 7.65 km on average and up to -20.89 km on `LAX-ICN`.
- For **connecting flights booked on a single ticket** (ECJ Case C-559/16, *Bossen v Brussels Airlines*), EU261 and UK261 score **direct origin-to-final-destination** great-circle km rather than the sum of flown segments (e.g., `EDI-LHR-JFK`: 6,089 km flown vs 5,239 km direct).

## References

- Interactive Calculator: https://flightmilecalculator.com/
- EU261 / UK261 Guide: https://flightmilecalculator.com/guides/eu261-flight-distance-compensation/
- Batch CSV Tool: https://flightmilecalculator.com/batch-calculator/
- Documentation (Read the Docs): https://flight-miles-geodesic.readthedocs.io/en/latest/
- Benchmark CSV (MIT, Zenodo DOI): https://zenodo.org/records/25741259
