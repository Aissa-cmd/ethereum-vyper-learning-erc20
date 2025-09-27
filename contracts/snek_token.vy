# pragma version 0.4.3
"""
@title ERC20
@author Aissa-cmd
@license MIT
@notice This an example of an ERC20 using snekmate dependency
"""

# ------------------------------------------------------------------
#                             IMPORTS
# ------------------------------------------------------------------
from ethereum.ercs import IERC20

implements: IERC20

from snekmate.auth import ownable as ow
from snekmate.tokens import erc20

initializes: ow
initializes: erc20[ownable := ow]
exports: erc20.__interface__

# ------------------------------------------------------------------
#                         STATE VARIABLES
# ------------------------------------------------------------------
NAME: constant(String[25]) = "snek_token"
SYMBOL: constant(String[5]) = "SNEK"
DECIMALS: constant(uint8) = 18

NAME_EIP712: constant(String[50]) = "snek_token"
VERSION_EIP712: constant(String[20]) = "1"

# ------------------------------------------------------------------
#                            FUNCTIONS
# ------------------------------------------------------------------
@deploy
def __init__(
    initial_supply: uint256,
    # name_: String[25],# symbol_: String[5],# decimals_: uint8,# name_eip712_: String[50],# version_eip712_: String[20],
):
    ow.__init__()
    erc20.__init__(
        NAME,
        SYMBOL,
        DECIMALS,
        NAME_EIP712,
        VERSION_EIP712,
    )
    erc20._mint(msg.sender, initial_supply)


# This is a bug! Remove it (but our stateful tests should catch it!)
@external
def super_mint():
    # We forget to update the total supply!
    amount: uint256 = as_wei_value(100, "ether")
    # erc20.totalSupply += amount
    erc20.balanceOf[msg.sender] = erc20.balanceOf[msg.sender] + amount
    log IERC20.Transfer(empty(address), msg.sender, amount)
