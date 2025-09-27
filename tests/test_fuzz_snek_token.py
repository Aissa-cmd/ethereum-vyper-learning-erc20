import boa
from boa.test.strategies import strategy as boa_st
from boa.util.abi import Address
from eth.constants import UINT_256_MAX, ZERO_ADDRESS
from hypothesis import assume
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, initialize, invariant, rule

from script.deploy_snek_token import deploy_snek_token

MINTERS_SIZE = 10


class TokenStateMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()

    @initialize()
    def setup(self):
        self.contract = deploy_snek_token()
        self.minters = [Address("0x" + ZERO_ADDRESS.hex())]
        while Address("0x" + ZERO_ADDRESS.hex()) in self.minters:
            self.minters = [boa.env.generate_address() for _ in range(MINTERS_SIZE)]

    @rule(
        miner_seed=st.integers(min_value=0, max_value=MINTERS_SIZE - 1),
        amount=boa_st("uint256"),
    )
    def mint(self, miner_seed, amount):
        assume(self.contract.totalSupply() + amount < UINT_256_MAX)
        address = self.minters[miner_seed]
        self.contract.mint(address, amount)

    @rule(miner_seed=st.integers(min_value=0, max_value=MINTERS_SIZE - 1))
    def super_mint(self, miner_seed):
        address = self.minters[miner_seed]
        with boa.env.prank(address):
            self.contract.super_mint()

    @invariant()
    def user_balance_should_never_exceed_total_supply(self):
        total_supply = self.contract.totalSupply()
        for address in self.minters:
            balance = self.contract.balanceOf(address)
            assert (
                balance <= total_supply
            ), f"Address {address} balance exceeds total supply"


TokenStateMachine = TokenStateMachine.TestCase
