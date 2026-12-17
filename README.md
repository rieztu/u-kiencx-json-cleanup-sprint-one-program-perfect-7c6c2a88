# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rieztu/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rieztu/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` is a dependency-free Python 3 program (standard library only).
It reads a JSON array of objects from stdin, keeps the first record for
each `id` — later duplicates are dropped whatever data they carry —
sorts the survivors by ascending numeric `id` (negatives first, exact
at the safe-integer extremes), and writes the resulting JSON array to
stdout with every field of each surviving record preserved. An empty
array in gives `[]` out.

Dedupe is a single linear pass with a dict; the sort of the survivors
is the only super-linear step.

## Run

```sh
echo '[{"id":3,"v":"c"},{"id":-2,"v":"a"},{"id":3,"v":"dup"},{"id":0}]' | python3 main.py
# [{"id":-2,"v":"a"},{"id":0},{"id":3,"v":"c"}]
```

## License

MIT — see [LICENSE](LICENSE).
