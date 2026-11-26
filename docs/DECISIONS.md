# Decisions

One line per methodological decision: what you chose, why, and what it changed.
Agents append here via the `/new-feature` skill; you append here by hand.

- Exclude `casual`, `registered`: they sum to `cnt` exactly. Leaky model R^2 1.000 -> honest ridge 0.583.
- Exclude `cnt_2d_bfr`: a shipped 2-day lag we cannot test the alignment of. Build our own lags instead.
- Exclude `instant`, `yr`, `days_since_2011`: time indexes let a tree predict a flat constant past 2011 and a linear model extrapolate a trend we have no grounds for.
- Split 2011 / H1 2012 / H2 2012 by date. Test set touched once, after all feature work.
- Report mean and persistence baselines with every score. Persistence (test R^2 0.510, MAE 840) is within 0.07 R^2 of ridge and beats it on MAE; that caveat goes in the report.
- 11/25/2026: Add `temp_x_hum` (temp x hum, same-day pointwise product): available at prediction time like weather_severity, no lag history. Validation R^2 ridge 0.6475 -> 0.6493 (+0.002), hgb 0.2185 -> 0.2129 (-0.006); both inside noise for 182 days, kept with the caveat that the gain is not distinguishable from zero.
-Tested log1p target transformation on the validation set; rejected it because it did not improve HGB performance and substantially degraded Ridge performance.
