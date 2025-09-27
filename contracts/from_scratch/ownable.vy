# pragma version 0.4.3
# @license MIT

owner: public(address)


event OwnershipTransferred:
    previousOwner: indexed(address)
    newOwner: indexed(address)


@deploy
def __init__():
    self.owner = msg.sender
    log OwnershipTransferred(previousOwner=empty(address), newOwner=self.owner)


@internal
def _only_owner():
    assert msg.sender == self.owner, "Only owner"


@external
def transferOwnership(newOwner: address):
    self._only_owner()
    assert newOwner != empty(address), "Zero address"
    previous: address = self.owner
    self.owner = newOwner
    log OwnershipTransferred(previousOwner=previous, newOwner=newOwner)


@external
def renounceOwnership():
    self._only_owner()
    previous: address = self.owner
    self.owner = empty(address)
    log OwnershipTransferred(previousOwner=previous, newOwner=empty(address))
