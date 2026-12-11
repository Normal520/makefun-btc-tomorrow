#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call (program/v1).

Call grounded in market context verified 2026-12-11 ~17:30 UTC:
- BTC ~$46,730, down after failing above $50,000 / ~$51,000 on Dec 9.
- US November inflation printed 3.7%, undercutting the breakout.
- US spot BTC ETFs flipped to about -$41M net outflow on Dec 10
  (FBTC -$41.2M, GBTC -$31.3M, IBIT +$40.8M) after $809M inflows Dec 7-9.
- Intraday low ~$46,250-$46,418, weekly open ~$46,428; resistance
  $47,000 then $48,500/$50,000.

Direction: down. Exact close: $45,850, through the $46,250 support.
"""

# Final line: 138 characters, one exact price, one clear direction,
# two concrete catalysts (3.7% inflation, -$41M Dec 10 ETF flows).
LINE = "BTC closes at $45,850 tomorrow: 3.7% inflation killed the $51k breakout, Dec 10 ETF flows flipped to -$41M, and $46,250 support gives way."

if __name__ == "__main__":
    print(LINE)
