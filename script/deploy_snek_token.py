from typing import cast

from eth_utils import to_wei
from moccasin.boa_tools import VyperContract, VyperDeployer
from moccasin.config import get_active_network

from contracts import snek_token

INITIAL_SUPPLY = to_wei(1000, "ether")


def deploy_snek_token() -> VyperContract:
    contract: VyperContract = cast(VyperDeployer, snek_token).deploy(INITIAL_SUPPLY)

    active_network = get_active_network()
    if (
        active_network.has_explorer()
        and not active_network.is_local_or_forked_network()
    ):
        result = active_network.moccasin_verify(contract)
        result.wait_for_verification()

    print(f"Deployed to {contract.address}")

    return contract


def moccasin_main() -> VyperContract:
    return deploy_snek_token()
