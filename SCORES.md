# Scores at every walk length

The numbers behind the two plots in the [README](README.md). All three setups got the same pictures and the same questions.

| Walk | Normal Qwen4 | LastKV, KV sharing off | LastKV | Normal Qwen4 | LastKV, KV sharing off | LastKV |
|---|---|---|---|---|---|---|
| | **what was on table X** | | | **which table had the object** | | |
| 4 min | 26.7 / 27 | 27.0 / 27 | 26.3 / 27 | 3 / 3 | 3 / 3 | 3 / 3 |
| 8 min | 52.7 / 54 | 53.7 / 54 | 52.0 / 54 | 6 / 6 | 6 / 6 | 6 / 6 |
| 12 min | 78.2 / 80 | 80.0 / 80 | 62.3 / 80 | 8 / 8 | 8 / 8 | 7 / 8 |
| 16 min | 104.8 / 108 | 108.0 / 108 | 81.7 / 108 | 11 / 11 | 11 / 11 | 9 / 11 |
| 20 min | 129.7 / 135 | 135.0 / 135 | 88.8 / 135 | 13 / 13 | 13 / 13 | 10 / 13 |
| 24 min | 158.7 / 161 | 161.0 / 161 | 91.5 / 161 | 14 / 16 | 15 / 16 | 8 / 16 |
| 28 min | 93.2 / 94 | 94.0 / 94 | 42.2 / 94 | 17 / 19 | 18 / 19 | 11 / 19 |
| 32 min | 106.7 / 108 | 108.0 / 108 | 55.2 / 108 | 18 / 20 | 18 / 20 | 9 / 20 |
| 40 min | 131.3 / 134 | 134.0 / 134 | 59.0 / 134 | 23 / 26 | 23 / 26 | 13 / 26 |
| 47.5 min | 104.3 / 106 | 105.7 / 106 | 43.2 / 106 | 27 / 31 | 27 / 31 | 10 / 31 |

"What was on table X" gives a time and a table and asks for the three things on it. The other question names a one-off object and asks for its table.
On the 130-minute walk, which normal Qwen4 cannot hold, LastKV got 6.3 / 30 and 11 / 30 (guessing the things gives about 18%).

See [every table stop with its pictures and answers](TABLES.md) for the 47.5-minute walk. Every answer is in [`results/`](results).
