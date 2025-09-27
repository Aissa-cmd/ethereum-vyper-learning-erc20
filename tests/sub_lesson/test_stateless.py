from typing import cast

import pytest
from boa.test.strategies import strategy
from hypothesis import HealthCheck, given, settings
from moccasin.boa_tools import VyperContract, VyperDeployer

from contracts.sub_lesson import stateless_fuzz_solvable


@pytest.fixture(scope="function")
def contract() -> VyperContract:
    return cast(VyperDeployer, stateless_fuzz_solvable).deploy()


@settings(
    max_examples=1000, suppress_health_check=[HealthCheck.function_scoped_fixture]
)
@given(input_val=strategy("uint256"))
def test_always_returns_input(contract, input_val):
    print(input_val)
    assert contract.always_returns_input_number(input_val) == input_val
