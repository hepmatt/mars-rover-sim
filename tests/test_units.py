import math

import pytest

from rover.units import deg_to_rad

def test_180_degrees_is_pi():
    assert deg_to_rad(180) == pytest.approx(math.pi)
   
def test_3_degrees():
    assert deg_to_rad(3) == pytest.approx(math.pi / 60)