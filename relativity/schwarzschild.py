"""Schwarzschild black hole calculations."""

from math import isfinite, sqrt
from numbers import Real

from .constants import G_SI, C_SI


def _validate_mass(mass_kg: float) -> float:
    if isinstance(mass_kg, bool) or not isinstance(mass_kg, Real):
        raise TypeError("Mass must be a real numerical value.")

    mass_kg = float(mass_kg)

    if not isfinite(mass_kg) or mass_kg <= 0:
        raise ValueError("Mass must be finite and positive.")

    return mass_kg


def schwarzschild_radius(mass_kg: float) -> float:
    """Calculate the Schwarzschild radius in metres."""
    mass_kg = _validate_mass(mass_kg)
    return 2 * G_SI * mass_kg / C_SI**2


def photon_sphere_radius(mass_kg: float) -> float:
    """Calculate the photon sphere radius in metres."""
    mass_kg = _validate_mass(mass_kg)
    return 3 * G_SI * mass_kg / C_SI**2


def critical_impact_parameter(mass_kg: float) -> float:
    """Calculate the critical photon impact parameter in metres."""
    mass_kg = _validate_mass(mass_kg)
    return 3 * sqrt(3) * G_SI * mass_kg / C_SI**2