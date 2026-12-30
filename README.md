# Diesel prices and road freight prices

When diesel gets more expensive, does it cost more to move goods by road? I looked at this using UK data and Python.

![Chart](chart.png)

## What I did
1. Took quarterly diesel pump prices (without VAT) and the ONS price index for road freight.
2. Worked out the % change in each compared with a year earlier.
3. Found the correlation and drew a line of best fit.

## Results (2004 Q3 to 2026 Q3)
- The two move closely together: correlation **0.77**.
- A 10% rise in diesel goes with freight prices about **1.6 points** higher.

## What this does not show
- It does not prove diesel *causes* the change. Inflation or high demand could push both up.
- It does not check whether freight prices react later.
- The yearly changes overlap, so 89 quarters is less data than it sounds.

## Run it
    pip install -r requirements.txt
    python analysis.py

## Data
- [Weekly road fuel prices](https://www.gov.uk/government/statistics/weekly-road-fuel-prices), GOV.UK
- [Road freight price index (HQEB)](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/hqeb/sppi), ONS

Contains public sector information licensed under the Open Government Licence v3.0.
