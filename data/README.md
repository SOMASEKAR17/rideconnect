# Data for RideConnect

## Sample campus dataset (in this folder)

Made-up data for testing ride matching and fare splitting. Places are approximate coordinates of trips students usually take from VIT Vellore.

| File | Rows | What it holds |
|---|---|---|
| users.csv | 40 | riders and drivers, hostel block, verification status, rating |
| ride_offers.csv | 30 | offers from VIT Main Gate with departure time, seats, distance, total trip cost |
| ride_requests.csv | 60 | rider requests with wanted departure time, seats and how long they can wait |

Regenerate with `python generate_sample_data.py` (fixed seed, so the output is the same every time).

## Public datasets we plan to use

| Dataset | Source | Use in RideConnect |
|---|---|---|
| OpenStreetMap extract, India Southern Zone (.osm.pbf) | download.geofabrik.de/asia/india.html | road network around Vellore for routing, distance and detour checks |
| Chicago Transportation Network Providers - Trips | data.cityofchicago.org | real rideshare trips including shared/pooled trips, to test matching and fare split |
| NYC TLC Trip Record Data (High Volume FHV) | nyc.gov/site/tlc/about/tlc-trip-record-data.page | large trip volumes for load testing the matcher (Exp 9) |
