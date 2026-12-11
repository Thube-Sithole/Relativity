
import math

import pytest

from relativity.constants import SOLAR_MASS_KG

from relativity.schwarzschild import (
    schwarzschild_radius,
    photon_sphere_radius,
    critical_impact_parameter,
)


def test_solar_mass_schwarzschild_radius():
    radius = schwarzschild_radius(SOLAR_MASS_KG)

    assert radius == pytest.approx(
        2953.25,
        abs=0.01
    )


def test_photon_sphere_is_1_5_schwarzschild_radii():
    rs = schwarzschild_radius(SOLAR_MASS_KG)
    rph = photon_sphere_radius(SOLAR_MASS_KG)

    assert rph == pytest.approx(1.5 * rs)


def test_critical_impact_parameter():
    rs = schwarzschild_radius(SOLAR_MASS_KG)
    bc = critical_impact_parameter(SOLAR_MASS_KG)

    expected_ratio = 3 * math.sqrt(3) / 2

    assert bc / rs == pytest.approx(expected_ratio)


def test_black_hole_mass_scaling():
    mass = SOLAR_MASS_KG

    radius_one = schwarzschild_radius(mass)
    radius_two = schwarzschild_radius(2 * mass)

    assert radius_two == pytest.approx(2 * radius_one)


@pytest.mark.parametrize(
    "mass",
    [0, -1, float("nan"), float("inf")]
)
def test_invalid_mass_is_rejected(mass):
    with pytest.raises(ValueError):
        schwarzschild_radius(mass)


def test_non_numeric_mass_is_rejected():
    with pytest.raises(TypeError):
        schwarzschild_radius("one solar mass")
