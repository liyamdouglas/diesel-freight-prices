# Diesel prices and road freight prices

When diesel gets more expensive, does it cost more to move goods by road? A short Python project using UK data.

![Chart](chart.png)

## What I did
1. Took quarterly diesel pump prices (without VAT) and the ONS price index for road freight.
2. Worked out how much each had changed compared with a year earlier.
3. Measured how closely they move together (correlation) and drew a line of best fit.

## What I found (2004 Q3 to 2026 Q3)
- The two move closely together: correlation **0.77**.
- A 10% rise in diesel goes with freight prices about **1.6 points** higher.

## What this does not show
- It does not prove diesel *causes* the change. General inflation or strong demand could push both up.
- It only looks at the same year-long window, not delayed effects.
- The yearly changes overlap, so there is less independent information than 89 quarters suggests.

## Run it
    pip install -r requirements.txt
    python analysis.py

## Data
- [Weekly road fuel prices](https://www.gov.uk/government/statistics/weekly-road-fuel-prices), GOV.UK
- [Road freight price index (HQEB)](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/hqeb/sppi), ONS

Contains public sector information licensed under the Open Government Licence v3.0.
