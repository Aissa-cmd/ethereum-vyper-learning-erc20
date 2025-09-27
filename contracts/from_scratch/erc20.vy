# pragma version 0.4.3
# @license MIT

# ------------------------------------------------------------------
#                             IMPORTS
# ------------------------------------------------------------------
from . import ownable

initializes: ownable
exports: ownable.__interface__

# ------------------------------------------------------------------
#                              EVENTS
# ------------------------------------------------------------------
event Transfer:
    sender: indexed(address)
    receiver: indexed(address)
    value: uint256


event Approval:
    owner: indexed(address)
    spender: indexed(address)
    value: uint256


# ------------------------------------------------------------------
#                         STATE VARIABLES
# ------------------------------------------------------------------
name: public(immutable(String[32]))
symbol: public(immutable(String[32]))
decimals: public(immutable(uint8))

totalSupply: public(uint256)
balanceOf: public(HashMap[address, uint256])
allowance: public(HashMap[address, HashMap[address, uint256]])

# ------------------------------------------------------------------
#                            FUNCTIONS
# ------------------------------------------------------------------
@deploy
def __init__(_name: String[32], _symbol: String[32], _decimals: uint8):
    ownable.__init__()
    name = _name
    symbol = _symbol
    decimals = _decimals
    self._mint(msg.sender, as_wei_value(1, "ether"))


@external
def transfer(_to: address, _value: uint256) -> bool:
    return self._transfer(msg.sender, _to, _value)


@external
def transferFrom(_from: address, _to: address, _value: uint256) -> bool:
    assert (
        self.allowance[_from][msg.sender] >= _value
    ), "ERC20: allowance too low"

    self.allowance[_from][msg.sender] -= _value

    log Approval(owner=_from, spender=msg.sender, value=self.allowance[_from][msg.sender])

    return self._transfer(_from, _to, _value)


@external
def approve(spender: address, _value: uint256) -> bool:
    self.allowance[msg.sender][spender] += _value

    log Approval(owner=msg.sender, spender=spender, value=self.allowance[msg.sender][spender])

    return True


@external
def mint(_to: address, _value: uint256):
    ownable._only_owner()
    self._mint(_to, _value)


@external
def burn(_from: address, _value: uint256):
    ownable._only_owner()
    self._burn(_from, _value)


@internal
def _transfer(_from: address, _to: address, _value: uint256) -> bool:
    assert self.balanceOf[_from] >= _value, "ERC20: insufficient balance"

    self.balanceOf[_from] -= _value
    self.balanceOf[_to] += _value

    log Transfer(sender=_from, receiver=_to, value=_value)

    return True


@internal
def _mint(_to: address, _value: uint256):
    self.balanceOf[_to] += _value
    self.totalSupply += _value

    log Transfer(sender=empty(address), receiver=_to, value=_value)


@internal
def _burn(_from: address, _value: uint256):
    self.balanceOf[_from] -= _value
    self.totalSupply -= _value

    log Transfer(sender=_from, receiver=empty(address), value=_value)
