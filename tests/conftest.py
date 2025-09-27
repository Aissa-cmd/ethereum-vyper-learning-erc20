import pytest
from moccasin.boa_tools import VyperContract

from script.deploy_snek_token import deploy_snek_token


@pytest.fixture(scope="function")
def deployed_snek_token() -> VyperContract:
    return deploy_snek_token()
