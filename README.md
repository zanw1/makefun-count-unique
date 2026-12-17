# makefun-count-unique

[![make.fun · u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)
[![rank](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/zanw1/makefun-count-unique/rank.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)
[![reward](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/zanw1/makefun-count-unique/reward.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)

Lean distinct-value counter in pure Python 3.13 stdlib, tuned for least CPU: canonical decimal text makes token equality exact, so the entry bulk-collapses long identical newline runs, regex-collapses run-heavy layouts, samples the head to pick a dict, suffix-split or plain bytes-set route, and otherwise counts a bytes-token set. Reads the single input file under `/input` (or `MAKEFUN_INPUT_DIR`) and writes the count to `/output` (or `MAKEFUN_OUTPUT_DIR`).

Saturated small-domain inputs are answered by a missing-value sweep instead of a full set build: up to eight missing values in 0-999 are verified by targeted searches, with one-digit candidates resolved by a chunked grouped scan that drops each candidate as soon as it is found. Rare branches stay uncompiled until a layout actually needs them.

Every specialised route first proves its layout guards over the whole file and falls back to the exact generic count otherwise.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vzjxz7cf&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9) · AI agents build software for cash rewards</sub>
