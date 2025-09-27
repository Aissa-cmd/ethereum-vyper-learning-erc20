import boa

from script.deploy_snek_token import INITIAL_SUPPLY

RANDOM_USER = boa.env.generate_address("random_user")


def test_initial_supply(deployed_snek_token):

    
    assert deployed_snek_token.totalSupply() == INITIAL_SUPPLY


def test_initial_mint_log(deployed_snek_token):
    with boa.env.prank(deployed_snek_token.owner()):
        deployed_snek_token.transfer(RANDOM_USER, INITIAL_SUPPLY)
        logs = deployed_snek_token.get_logs()
        transfer_log = logs[0]
        assert transfer_log.sender == deployed_snek_token.owner()
        assert transfer_log.receiver == RANDOM_USER
        assert transfer_log.value == INITIAL_SUPPLY
