# GL-EXP-001 — Schwarzschild Black Hole Shadow Reconstruction

**Status:** Planned  
**Research area:** General relativity / computational astrophysics  
**Model:** Idealised, non-rotating, uncharged Schwarzschild black hole

## Research question

Can numerical integration of null geodesics reproduce the analytical critical impact parameter that separates captured and escaping photon trajectories in Schwarzschild spacetime?

## Objectives

1. Calculate the Schwarzschild radius for a specified black hole mass.
2. Establish the photon-sphere radius analytically.
3. Derive the critical impact parameter.
4. Integrate photon trajectories numerically.
5. Classify trajectories as captured or escaping.
6. Estimate the critical impact parameter numerically.
7. Compare numerical results with analytical predictions.
8. Evaluate numerical sensitivity and convergence.

## Analytical reference

Schwarzschild radius:

$r_s = \\frac{2GM}{c^2}$

Photon-sphere radius:

$r_{ph} = \\frac{3GM}{c^2} = \\frac{3}{2}r_s$

Critical impact parameter:

$b_c = \\frac{3\\sqrt{3}GM}{c^2} = \\frac{3\\sqrt{3}}{2}r_s$

Dimensionless critical impact parameter:

$\\frac{b_c}{r_s} = \\frac{3\\sqrt{3}}{2} \\approx 2.598076211$

## Modelling assumptions

- The spacetime is described by the Schwarzschild solution.
- The black hole is non-rotating and uncharged.
- Photon motion is modelled as null geodesic motion.
- Initial development uses an equatorial-plane orbit formulation.
- Numerical capture is detected at a finite radius outside the Schwarzschild-coordinate horizon.
- The initial finite-radius launch approximates an incoming photon from a distant source.

## Numerical method

The dimensionless orbit equation is:

$\\frac{d^2u}{d\\phi^2} + u = \\frac{3}{2}u^2$

where `u = r_s/r`.

Writing `v = du/dφ` gives:

$\\frac{du}{d\\phi}=v, \\qquad \\frac{dv}{d\\phi}=\\frac{3}{2}u^2-u$

The system will be integrated with an adaptive ODE solver. The initial numerical implementation must document its finite starting radius, event conditions, tolerances, and step-size limits.

## Validation criteria

- Schwarzschild radius agrees with the analytical expression.
- Photon sphere is at `1.5 r_s`.
- Critical impact parameter approaches `2.598076211 r_s`.
- A test ray with impact parameter clearly below critical is captured.
- A test ray clearly above critical escapes.
- The estimated critical boundary is stable under tighter integration tolerances and changes to the initial radius and capture threshold.
- Results are reproducible and documented.

## Results

To be completed after running the experiment.

## Limitations

The initial capture map is not a radiative-transfer image and does not model an emitting accretion disk. A numerically traced shadow boundary on an observer's image plane will be developed after the orbit solver is validated.
