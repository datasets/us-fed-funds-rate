The Fed raised its policy rate from near zero to 5.3% between early 2022 and mid-2023, and no recession followed: unemployment never went above 4.2% through 2024 and there has been no NBER-dated recession to November 2026. The Federal Reserve's policy interest rate every month since July 1954, with the US unemployment rate, consumer price inflation and the recession dates set by the National Bureau of Economic Research, plus a table of every US recession since 1857.

## What stands out

Between February 2022 and August 2023 the Fed raised its rate from 0.08% to 5.33%, the biggest rise over any 18 months since 1981, to fight inflation that peaked at 9% in June 2022. Unemployment stayed between 3.4% and 4.2% from then through 2024, and there has been no NBER-dated recession since (to November 2026). After cutting to 3.6% by January 2026, the Fed began raising its rate again in September 2026 with inflation back near 4%.

## Data

- `monthly`: effective federal funds rate (monthly average), unemployment rate, consumer price inflation over the previous 12 months, and a recession flag, from July 1954 to November 2026.
- `recessions`: every NBER-dated US recession since 1857: peak month, trough month and length.

## Coverage and method

The federal funds rate is the effective (market) rate, a monthly average, not the target range the Fed announces. Inflation is calculated here from the seasonally adjusted CPI-U index. The October 2025 unemployment rate and CPI were never published because of the government shutdown, so those cells, and inflation for October 2026, are blank. The recession flag marks months from the month after an NBER peak to the trough; the NBER dates recessions months or years after the fact, so the latest months may be revised.

Run `python3 scripts/build.py` to rebuild the CSVs from the files in `archive/`. This is a frozen snapshot retrieved on 13 December 2026.

## Source and licence

[Board of Governors of the Federal Reserve System, federal funds effective rate](https://fred.stlouisfed.org/series/FEDFUNDS); [US Bureau of Labor Statistics, unemployment rate](https://fred.stlouisfed.org/series/UNRATE) and [consumer price index](https://fred.stlouisfed.org/series/CPIAUCSL), all retrieved through FRED, Federal Reserve Bank of St. Louis. These are works of the US federal government and in the public domain. Recession dates and the monthly recession flag (derived by DataHub): [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions) (dates are facts; NBER asks for attribution). Compiled by DataHub.
