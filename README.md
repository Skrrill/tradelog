# TradeLog

## Database schema

Four tables in PostgreSQL: setups, rules, trades and candles. rules and trades point to setups through setup_id; candles uses (symbol, timeframe, ts) as its primary key so a candle can't be imported twice.

![Schema](docs/schema.jpg)

Create it with: psql tradelog -f db/schema.sql
