"""
utils/logger.py
----------------
Very small wrapper around Python's built-in `logging` module.

WHY:
Instead of scattering `print()` statements everywhere (which are
hard to turn off later), every screen/service imports `log` from
here and calls log.info(...) / log.error(...) etc.

To silence all logs later, just change LOG_LEVEL below.
"""

import logging

# Change to logging.WARNING or logging.ERROR to reduce noise later.
LOG_LEVEL = logging.INFO

logging.basicConfig(
    level=LOG_LEVEL,
    format="[%(asctime)s] %(levelname)s - %(name)s - %(message)s",
    datefmt="%H:%M:%S",
)

# Every file should do: `from utils.logger import log`
log = logging.getLogger("P2_SnS")
