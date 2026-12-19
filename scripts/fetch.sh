#!/bin/sh
# Download NESO's Historic GB Generation Mix (half-hourly since 2009, about 65 MB) into raw/ (not committed).
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://api.neso.energy/dataset/88313ae5-94e4-4ddc-a790-593554d8c6b9/resource/f93d1835-75bc-43e5-84ad-12472b180a98/download/df_fuel_ckan.csv -o raw/df_fuel_ckan.csv
head -1 raw/df_fuel_ckan.csv | grep -q '^DATETIME,GAS,COAL,' || { echo "unexpected NESO file" >&2; exit 1; }
