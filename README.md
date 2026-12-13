# OrchardWindow

OrchardWindow is a small Python example for repository documentation tests.
It groups whole minutes since midnight into fixed intervals for orchard sensor readings.
The public function `window_start` returns the first minute of the interval.
Each interval includes its first minute and excludes the next start.
The constant `WINDOW_MINUTES` in `orchard.py` determines the interval width.

Run `python3 -m unittest -v` to check the boundary cases. No dependencies are required.
