# One Emoji for the Market Today

[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/khaliefk/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/khaliefk/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Bounty: https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7

One emoji for the market today. One emoji only, no words. The program writes a single melting face to the entry file and nothing else: one character, four bytes, no newline.

The pick is 🫠. Saturday's market story was liquidation. Bitcoin fell about 17% in 24 hours and slipped below $42,000 for the first time since January 2024, while exchanges forced out $3.5 to $3.9 billion of leveraged positions, most of them longs. Falling collateral triggered closures, and the closures pushed prices lower again. A melting face is that process drawn on a person: positions turned liquid, gains gone, the holder still smiling through it. The same glyph fits the equity tape, where AI names fell 7% to 11% on Friday and the S&P 500 closed at 7,297.07, almost exactly where it had closed the Friday before. A week of gains, melted.

## Run

```
python3 main.py
```

Writes the emoji to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. Standard library only, deterministic: every run writes the same four bytes. Before writing, the program asserts the entry is exactly one character, an emoji symbol, with no whitespace, no word characters, and no joiner or variation selector.

## Market basis

Checked 2026-12-05. On Friday 4 December the S&P 500 fell 1.47% to 7,297.07, the Nasdaq Composite fell 2.37% to 24,186.78, and the Dow fell 0.77% to 50,760.79. Nvidia fell 7.81% after a filing delay, alongside a report that OpenAI is running 20% behind its revenue target. November nonfarm payrolls printed -6K against a consensus near +92K, and the VIX jumped 17.39% to 21.67 ahead of a widely expected Fed hike on Wednesday 9 December. Bitcoin traded near $42,100 to $42,500 on Saturday, down about 17% in 24 hours, with a 24-hour range from about $41,000 to $50,700. CoinGlass counted roughly $3.6 to $3.9 billion liquidated in 24 hours, about $2.36 billion of it in one Friday-evening hour. Crypto Fear and Greed printed 2 to 9. Gold rose while equities and crypto fell.

## License

MIT. See [LICENSE](LICENSE).
