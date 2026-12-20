# What I checked, and what the agent got wrong

## What the agent got wrong

The agent had `MILES_PER_KM = 1.609` in fleet_utils.py. That value is km-per-mile (how many
kilometres are in a mile), not miles-per-km. So km_to_miles was multiplying in the wrong
direction and returning roughly 2.6x the correct answer. I caught this by checking the analysis
output — 100 km was coming back as 160.9 miles instead of ~62.1 miles. The correct constant is
0.621371 and I verified the fix made sense before accepting it.

## What I checked before I accepted its work

After the agent made all its changes I ran verify.py myself and read every PASS and FAIL line
rather than just trusting the agent's summary. I checked the checklist items one by one — the
wear percentage, the missing-reading handling, the rules being untouched, the average wear, and
the km-to-miles conversion. Only when I saw the PASS statements myself did I accept the work
as done.

## What the data actually said

The obvious assumption — that older, higher-mileage cars break down more  turned out to be
wrong. odometer_km and age_years had near-zero correlation with breakdowns. The real predictor
was km_since_service: cars that were overdue for a service broke down 9x more often than
recently serviced ones. avg_daily_km and load_factor also mattered. The risk score built from
those three columns correctly identified 8 of the top 10 highest-risk cars from the historical
data.
