"""Independent aggregate ORR calculation for DOI 10.1093/oncolo/oyaf337, Figure 3.

Requires NumPy and SciPy. Run python -B crosscheck.py with no data files.
Counts follow Figure 3 in display order. The first denominator is varied as a
sensitivity analysis only. No histology-specific effect is estimated.
"""

from math import log, sqrt

import numpy as np
from scipy.integrate import quad_vec
from scipy.optimize import root
from scipy.special import betaincinv, expit, logit, ndtri

TRIALS = ("Broto", "Cho", "Cousin", "Grilley-Olson", "Liu", "Tan", "Van Tine", "Wilky")
EVENTS = np.array([6, 14, 4, 13, 11, 23, 8, 8])
TOTALS = np.array([50, 48, 49, 18, 30, 29, 69, 32])
WALD = np.array([0.0, ndtri(0.025), ndtri(0.975)])


def dl(y, n, logits=False):
    """DL moment estimate, inverse variance weights, conventional Wald interval."""
    p = y / n
    effect = logit(p) if logits else p
    variance = 1 / y + 1 / (n - y) if logits else p * (1 - p) / n
    w = 1 / variance
    residual = effect - np.average(effect, weights=w)
    q = w @ residual**2
    df = len(y) - 1
    i2 = max(0, 1 - df / q)
    tau2 = max(0, (q - df) / (w.sum() - np.average(w, weights=w)))
    wr = 1 / (variance + tau2)
    result = np.average(effect, weights=wr) + WALD / sqrt(wr.sum())
    return expit(result) if logits else result, tau2, q, i2


def marginal(y, n, theta):
    """Return the marginal log likelihood, score and Hessian at mu, log(sigma).

    The latent log odds b follows N(mu, sigma**2). Differentiate its density
    with b fixed. At each b, the complete-data score is (x/sigma, x**2 - 1)
    for x=(b-mu)/sigma. The marginal score is its posterior mean. The Hessian
    is the expected complete-data Hessian plus the posterior score covariance.
    Integrate the five posterior moments together by adaptive Gauss-Kronrod.
    """
    mu, log_sigma = theta
    sigma = np.exp(log_sigma)
    saturated = y * np.log(y / n) + (n - y) * np.log1p(-y / n)

    def kernel(x):
        b = mu + sigma * x
        rel = y * b - n * np.logaddexp(0.0, b) - saturated
        weight = np.exp(rel - x * x / 2) / sqrt(2 * np.pi)
        return np.outer([1.0, x, x * x, x**3, x**4], weight)

    m, err = quad_vec(kernel, -np.inf, np.inf, epsrel=2e-11, epsabs=2e-12)
    assert err < 1e-8 and np.all(m[0] > 0)
    a, b, c, d = m[1:] / m[0]
    score = np.array([a.sum() / sigma, (b - 1).sum()])
    h11 = (b - a * a - 1).sum() / sigma**2
    h12 = (c - a * b - 2 * a).sum() / sigma
    h22 = (d - b * b - 2 * b).sum()
    return np.log(m[0]).sum(), score, np.array([[h11, h12], [h12, h22]])


def glmm(y, n, start=(-1.0, 0.0)):
    """Fit the binomial random-intercept model by maximum likelihood."""

    def equations(theta):
        _, score, hessian = marginal(y, n, theta)
        return score, hessian

    estimate = root(equations, start, jac=True, tol=1e-10)
    ll, score, h = marginal(y, n, estimate.x)
    assert np.max(np.abs(score)) < 1e-7 and np.all(np.linalg.eigvalsh(-h) > 0)
    mu, ls = estimate.x
    variance = np.linalg.inv(-h)[0, 0]
    return expit(mu + WALD * sqrt(variance)), np.exp(2 * ls), ll


def main():
    assert EVENTS.sum() == 87 and TOTALS.sum() == 325
    # Rounded individual estimates read from the plot, corroborated by exact
    # Clopper-Pearson limits. Values here are hundredths of a proportion.
    plotted = np.array(
        [
            [12, 5, 24],
            [29, 17, 44],
            [8, 2, 20],
            [72, 47, 90],
            [37, 20, 56],
            [79, 60, 92],
            [12, 5, 22],
            [25, 11, 43],
        ]
    )
    y, n = EVENTS, TOTALS
    exact = np.column_stack(
        (y / n, betaincinv(y, n - y + 1, 0.025), betaincinv(y + 1, n - y, 0.975))
    )
    np.testing.assert_array_equal(np.rint(100 * exact), plotted)
    # A sensitivity analysis using displayed proportions in the raw-proportion
    # variance formula. Fractional products below are not observed event counts.
    sensitivity = dl(plotted[:, 0] * n / 100, n)
    assert round(100 * sensitivity[3], 1) == 93.5
    np.testing.assert_array_equal(np.rint(100 * sensitivity[0]), [33, 17, 49])
    print(
        "Raw DL using rounded proportions only:",
        100 * sensitivity[0],
        "I squared (%)",
        100 * sensitivity[3],
    )
    print(
        "First n, total n, method, ORR/lower/upper (%), tau squared, Q, I squared (%)"
    )
    for first in [46, 50, 52]:
        n = TOTALS.copy()
        n[0] = first
        y = EVENTS
        raw, t_raw, q_raw, i_raw = dl(y, n)
        logodds, t_log, q_log, i_log = dl(y, n, logits=True)
        mixed, t_mixed, ll = glmm(y, n)
        for name, result, tau, q, i2 in (
            ("raw-DL", raw, t_raw, q_raw, i_raw),
            ("logit-DL", logodds, t_log, q_log, i_log),
            ("logit-GLMM", mixed, t_mixed, None, None),
        ):
            print(
                first,
                n.sum(),
                name,
                np.round(100 * result, 5),
                round(tau, 6),
                (f"{q:.5f} {100 * i2:.5f}" if q is not None else "— —"),
            )
        np.testing.assert_array_equal(np.rint(raw * 100), [33, 17, 49])
        expected = [29, 14, 51] if first == 52 else [30, 15, 51]
        np.testing.assert_array_equal(np.rint(mixed * 100), expected)
        assert round(i_raw * 100, 1) == {46: 93.5, 50: 93.6, 52: 93.6}[first]
        assert round(t_mixed, 4) == {46: 1.5038, 50: 1.5325, 52: 1.5467}[first]
        if first == 50:
            assert round(q_log, 2) == 61.34 and round(i_log * 100, 1) == 88.6
            assert round(t_log, 4) == 1.3343
            np.testing.assert_array_equal(np.rint(100 * logodds), [30, 15, 50])
            alternative = glmm(y, n, start=(-0.1, log(2.0)))
            np.testing.assert_allclose(alternative[0], mixed, atol=2e-8)
            np.testing.assert_allclose(alternative[1:], [t_mixed, ll], atol=2e-8)
    loo = []
    for k, name in enumerate(TRIALS):
        keep = np.arange(len(EVENTS)) != k
        loo.append(100 * glmm(EVENTS[keep], TOTALS[keep])[0][0])
        print(f"GLMM without {name}: {loo[-1]:.5f}%")

    assert round(min(loo)) == 23 and round(max(loo)) == 34
    assert TRIALS[np.argmin(loo)] == "Tan" and TRIALS[np.argmax(loo)] == "Cousin"


if __name__ == "__main__":
    main()
