import unittest
import numpy as np
from aqua_classifier.math_models import (LogisticRegression, logits_for, logits_for_reference,
                                         loss_gradient, loss_gradient_reference)


def batch(rng, n, v):
    out = []
    for _ in range(n):
        k = int(min(rng.integers(0, 6), v))
        out.append({int(j): float(x) for j, x in zip(rng.choice(v, k, replace=False), rng.random(k))})
    return out


class VectorizedMatchesReference(unittest.TestCase):
    def test_logits_loss_and_gradient_match_loop_version(self):
        rng = np.random.default_rng(7)
        for n, v in ((1, 3), (40, 25), (300, 120)):
            x = batch(rng, n, v); y = list(rng.integers(0, 7, n))
            w = rng.normal(0, .5, (7, v)); b = rng.normal(0, .2, 7)
            np.testing.assert_allclose(logits_for(w, b, x), logits_for_reference(w, b, x), rtol=1e-12, atol=1e-12)
            for reg in (0.0, 0.01):
                fast, slow = loss_gradient(w, b, x, y, reg), loss_gradient_reference(w, b, x, y, reg)
                self.assertAlmostEqual(fast[0], slow[0], places=12)
                np.testing.assert_allclose(fast[1], slow[1], rtol=1e-10, atol=1e-13)
                np.testing.assert_allclose(fast[2], slow[2], rtol=1e-10, atol=1e-13)

    def test_cache_never_reuses_a_different_list(self):
        w = np.ones((7, 3)); b = np.zeros(7)
        a = [{0: 1.0}]; first = logits_for(w, b, a)
        c = [{1: 2.0}, {2: 3.0}]; second = logits_for(w, b, c)
        self.assertEqual(first.shape, (1, 7)); self.assertEqual(second.shape, (2, 7))
        np.testing.assert_allclose(second[:, 0], [2.0, 3.0])

    def test_training_is_unchanged(self):
        rng = np.random.default_rng(3)
        x = batch(rng, 140, 30); y = [i % 7 for i in range(140)]
        xv = batch(rng, 35, 30); yv = [i % 7 for i in range(35)]
        fast = LogisticRegression(30, 3.0, 0.001).fit(x, y, xv, yv, max_epochs=60)
        w, b = np.zeros((7, 30)), np.zeros(7)
        for _ in range(fast.best_epoch):
            _, gw, gb = loss_gradient_reference(w, b, x, y, 0.001); w -= 3.0 * gw; b -= 3.0 * gb
        np.testing.assert_allclose(fast.weights, w, rtol=1e-9, atol=1e-12)


if __name__ == '__main__':
    unittest.main()
