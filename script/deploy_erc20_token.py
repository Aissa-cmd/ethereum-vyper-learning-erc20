from typing import cast

from moccasin.boa_tools import VyperContract, VyperDeployer
from moccasin.config import get_active_network

from contracts.from_scratch import erc20

NAME = "Aissa-cmd"
SYMBOL = "CMD"
DECIMALS = 18


def deploy_erc20_token() -> VyperContract:
    contract = cast(VyperDeployer, erc20).deploy(NAME, SYMBOL, DECIMALS)

    active_network = get_active_network()
    if (
        active_network.has_explorer()
        and not active_network.is_local_or_forked_network()
    ):
        result = active_network.moccasin_verify(contract)
        result.wait_for_verification()

    return contract


def moccasin_main() -> VyperContract:
    return deploy_erc20_token()
