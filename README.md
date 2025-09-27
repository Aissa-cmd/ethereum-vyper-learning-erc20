
# Vyper & Moccasin Learning Repository

This repository is a hands-on learning environment for smart contract development using [Vyper](https://vyper.readthedocs.io/en/stable/) and [Moccasin](https://github.com/pcaversaccio/moccasin). It also demonstrates testing with [pytest](https://docs.pytest.org/en/stable/) and [hypothesis](https://hypothesis.readthedocs.io/en/latest/) for both stateless and stateful fuzzing.

## Repository Structure

- **contracts/**
  - `snek_token.vy`: ERC20 token implementation using [pcaversaccio/snekmate](https://github.com/pcaversaccio/snekmate) as a base.
  - `from_scratch/erc20.vy`: ERC20 token written from scratch for educational purposes.
  - `from_scratch/ownable.vy`: Ownable contract written from scratch.
  - `sub_lesson/`: Additional contracts for fuzzing lessons.
- **script/**: Deployment scripts for the contracts.
- **tests/**: Test suite using pytest and hypothesis, including stateless and stateful fuzz tests.

## Getting Started

### Compiling Contracts
Use Vyper to compile contracts in the `contracts/` directory:
```bash
vyper contracts/snek_token.vy
vyper contracts/from_scratch/erc20.vy
vyper contracts/from_scratch/ownable.vy
```

### Running Tests
Run all tests with pytest:
```bash
mox test
```

#### Fuzz Testing
- **Stateless fuzzing**: See `tests/sub_lesson/test_stateless.py`
- **Stateful fuzzing**: See `tests/sub_lesson/test_statefull.py`

## Contracts Overview

### Snek Token (`snek_token.vy`)
- ERC20 implementation based on [snekmate](https://github.com/pcaversaccio/snekmate).
- Demonstrates best practices and modular contract design.

### From Scratch (`from_scratch/`)
- `erc20.vy`: Minimal ERC20 implementation for learning purposes.
- `ownable.vy`: Simple Ownable contract to demonstrate access control.

## Testing
- Uses [pytest](https://docs.pytest.org/en/stable/index.html) for unit and integration tests.
- Uses [hypothesis](https://hypothesis.readthedocs.io/en/latest/index.html) for fuzz testing (stateless and stateful).
- Test files are located in the `tests/` directory.

## Resources
- [Vyper Documentation](https://docs.vyperlang.org/en/stable/index.html)
- [Moccasin Documentation](https://cyfrin.github.io/moccasin/)
- [Snekmate Library](https://github.com/pcaversaccio/snekmate)
- [pytest Documentation](https://docs.pytest.org/en/stable/index.html)
- [hypothesis Documentation](https://hypothesis.readthedocs.io/en/latest/index.html)

## License
This repository is for educational purposes.
