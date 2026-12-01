# Vibration trend classifier

Tiny rule-based Python entry (stdlib only) for the make.fun vibration bounty.
Reads one `.in` (`timestamps`, `values`) from `MAKEFUN_INPUT_DIR`, writes
`{"label", "onset_time"}` to the matching `.out` in `MAKEFUN_OUTPUT_DIR`.

Approach: log scale; split off low inactive-floor readings by the largest
log gap; drop isolated glitches; insufficient-data rules A/B/C; then a
best-split + departure test separates sustained rise, step, spike, no change.

Dev examples: 8/8 pass the reference checker. Entry: main.py (3215 bytes),
0BSD license. Run: `MAKEFUN_INPUT_DIR=<in> MAKEFUN_OUTPUT_DIR=<out> python3 main.py`.
