import pytest

from app.utils.converters import duration_to_seconds

@pytest.mark.parametrize("duration, expected", [
    ('PT10S', 10),
    ('PT3M23S', 203),
    ('PT4M1S', 241),
    ('PT15M27S', 927),
    ('PT0H3M23S', 203),
    ('PT1H5M9S', 3_909),
])
def test_duration_to_sec(duration: str, expected: int):
    assert duration_to_seconds(duration) == expected

    