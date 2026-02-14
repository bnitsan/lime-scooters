# Lime Scooter Finder - Tel Aviv

Find nearby Lime scooters in Tel Aviv using the public GBFS API. No authentication required.

## Setup

```bash
uv sync
```

## Usage

```bash
# Default: scooters within 500m of Dizengoff Center
uv run python find_scooters.py

# Custom location
uv run python find_scooters.py --lat 32.08 --lon 34.78

# Smaller search radius
uv run python find_scooters.py --radius 200

# Only scooters with at least 5km battery range
uv run python find_scooters.py --min-range 5000

# Show top 5 closest
uv run python find_scooters.py --limit 5
```

## Example output

```
Searching for Lime scooters within 500m of (32.0753, 34.7748)...
Min battery range: 0m

Found 129 scooter(s):

#      Dist    Range Location
--------------------------------------------------
1       25m   33.7km  (32.07552, 34.77472)
2       45m   35.1km  (32.07498, 34.77509)
3       51m   34.6km  (32.07521, 34.77533)
```

## How it works

Queries Lime's public [GBFS](https://github.com/MobilityData/gbfs) (General Bikeshare Feed Specification) endpoint for Tel Aviv, which returns real-time locations and battery levels of ~1,000 scooters. Distances are calculated using the haversine formula.

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--lat` | 32.0753 | Latitude |
| `--lon` | 34.7748 | Longitude |
| `--radius` | 500 | Search radius in meters |
| `--min-range` | 0 | Minimum battery range in meters |
| `--limit` | 20 | Max results to show |
