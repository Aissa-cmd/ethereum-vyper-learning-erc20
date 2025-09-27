from typing import cast

from boa.test.strategies import strategy
from hypothesis import settings
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule
from moccasin.boa_tools import VyperDeployer

from contracts.sub_lesson import stateful_fuzz_solvable


class StatefullFuzzer(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.contract = cast(VyperDeployer, stateful_fuzz_solvable).deploy()
        print("Deployed contract")

    # "Rule" -> Actions, and can have properties / invariants
    # "Invariants" -> Properties that should always hold true

    @rule(input=strategy("uint256"))
    def change_number(self, input):
        self.contract.change_number(input)
        print(f"     [change_number] {input}")

    @rule(input=strategy("uint256"))
    def input_number_retuns_itself(self, input):
        result = self.contract.always_returns_input_number(input)
        print(f"     [input_number_retuns_itself] {input}")
        assert result == input, f"Expected {input} got {result}"


TestStatefullFuzzing = StatefullFuzzer.TestCase
TestStatefullFuzzing.settings = settings(max_examples=10000, stateful_step_count=50)
