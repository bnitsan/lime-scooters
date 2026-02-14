#!/usr/bin/env python3
"""Find Lime scooters near a point in Tel Aviv."""

import argparse
import math

import httpx

GBFS_URL = "https://data.lime.bike/api/partners/v2/gbfs/tel_aviv/free_bike_status"

# Default: Dizengoff Center, Tel Aviv
DEFAULT_LAT = 32.0753
DEFAULT_LON = 34.7748


def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return distance in meters between two lat/lon points."""
    R = 6_371_000  # Earth radius in meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlam = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def fetch_scooters() -> list[dict]:
    resp = httpx.get(GBFS_URL, timeout=15)
    resp.raise_for_status()
    return resp.json()["data"]["bikes"]


def find_nearby(lat: float, lon: float, radius_m: float, min_range_m: float = 0) -> list[dict]:
    scooters = fetch_scooters()
    results = []
    for s in scooters:
        if s.get("is_reserved") or s.get("is_disabled"):
            continue
        dist = haversine(lat, lon, s["lat"], s["lon"])
        if dist <= radius_m:
            range_m = s.get("current_range_meters", 0)
            if range_m >= min_range_m:
                results.append({
                    "id": s["bike_id"][:8],
                    "distance_m": round(dist),
                    "range_km": round(range_m / 1000, 1),
                    "lat": s["lat"],
                    "lon": s["lon"],
                })
    results.sort(key=lambda x: x["distance_m"])
    return results


def main():
    parser = argparse.ArgumentParser(description="Find nearby Lime scooters in Tel Aviv")
    parser.add_argument("--lat", type=float, default=DEFAULT_LAT, help="Latitude (default: Dizengoff Center)")
    parser.add_argument("--lon", type=float, default=DEFAULT_LON, help="Longitude (default: Dizengoff Center)")
    parser.add_argument("--radius", type=int, default=500, help="Search radius in meters (default: 500)")
    parser.add_argument("--min-range", type=int, default=0, help="Minimum battery range in meters (default: 0)")
    parser.add_argument("--limit", type=int, default=20, help="Max results to show (default: 20)")
    args = parser.parse_args()

    print(f"Searching for Lime scooters within {args.radius}m of ({args.lat}, {args.lon})...")
    print(f"Min battery range: {args.min_range}m\n")

    results = find_nearby(args.lat, args.lon, args.radius, args.min_range)

    if not results:
        print("No scooters found in that area.")
        return

    print(f"Found {len(results)} scooter(s):\n")
    print(f"{'#':<4} {'Dist':>6} {'Range':>8} {'Location'}")
    print("-" * 50)
    for i, s in enumerate(results[: args.limit], 1):
        maps_link = f"https://maps.google.com/?q={s['lat']},{s['lon']}"
        print(f"{i:<4} {s['distance_m']:>5}m {s['range_km']:>6.1f}km  ({s['lat']:.5f}, {s['lon']:.5f})")


if __name__ == "__main__":
    main()
