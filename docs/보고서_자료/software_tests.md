# Software test record

- Date: 16 December 2026. Code under test: commit `4f067cf`, Python 3.13, Linux container (not the Raspberry Pi), dummy display and audio.
- Full run without the `gpiozero` library: **82 passed, 1 failed** (334.93 s). The failure was `test_gpio_buttons_and_ears`: `ModuleNotFoundError: No module named 'gpiozero'`.
- After `pip install gpiozero`, that test was run again by itself with mock GPIO pins: **1 passed**.
- So all 83 tests pass once `gpiozero` is installed, and the earlier 82/83 and 83/83 counts differ only by that library. `scripts/setup.sh` installs it on the Pi.

These are software tests. They do not show that the physical buttons, camera or 60-minute operation are reliable.
