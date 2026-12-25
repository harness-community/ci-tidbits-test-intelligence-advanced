import time

import pytest


@pytest.fixture(autouse=True)
def slow_on_purpose():
    """Every test waits 4 seconds, like the tests in a bigger app."""
    time.sleep(4)
