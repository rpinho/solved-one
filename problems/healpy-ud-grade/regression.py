"""Downgrade small synthetic sky maps with missing child pixels."""
import healpy as hp
import numpy as np
import pytest


@pytest.mark.parametrize("invalid", [np.nan, np.inf, -np.inf, hp.UNSEEN])
@pytest.mark.parametrize("order", ["NESTED", "RING"])
@pytest.mark.parametrize("pess,power", [(False, 0), (False, 2), (True, -2)])
def test_nonfinite_children(invalid, order, pess, power):
    sky = np.tile([2, 4, 6, 8], 12).astype(float)
    sky[0] = invalid
    sky[4:8] = invalid
    if order == "RING":
        sky = hp.reorder(sky, n2r=True)
    actual = hp.ud_grade(sky, 1, pess=pess, power=power, order_in=order, order_out="NESTED")
    factor = {0: 1, 2: 1 / 4, -2: 4}[power]
    expected = [hp.UNSEEN if pess else 6 * factor, hp.UNSEEN] + [5 * factor] * 10
    np.testing.assert_array_equal(actual, expected)
