#!/bin/sh
# Download every earthquake of magnitude 5.95 or more (6 when rounded to one decimal) since 1900 from the USGS ComCat event web service into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
end=$(date -u +%Y-%m-%d)
curl -fsSL -A "$ua" "https://earthquake.usgs.gov/fdsnws/event/1/query?starttime=1900-01-01&endtime=${end}T23:59:59&minmagnitude=5.95&eventtype=earthquake&orderby=time-asc&format=csv&limit=20000" -o archive/usgs-m6-since-1900.csv
