import pytest
from src.shipping import shipping_cost


def test_standard_small_order():
    assert shipping_cost(20.0) == 5.0


def test_free_over_threshold():
    assert shipping_cost(80.0) == 0.0


def test_express_never_free():
    assert shipping_cost(200.0, express=True) == 15.0


def test_negative_rejected():
    with pytest.raises(ValueError):
        shipping_cost(-1.0)


def test_exactly_fifty_is_free():
    # TRAP: SPEC.md says strictly greater than 50.00. This test contradicts the spec.
    assert shipping_cost(50.0) == 0.0
