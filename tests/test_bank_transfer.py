import pytest
from hypothesis import given, strategies as st

from src.bank_transfer import BankAccount, InsufficientFunds


def test_transfer_entire_balance() -> None:
    source, target = BankAccount(40), BankAccount()
    source.transfer(target, 40)
    assert (source.balance, target.balance) == (0, 40)


# region strategy
@st.composite
def transfers(draw: st.DrawFn) -> tuple[int, int, int]:
    balance = draw(st.integers(min_value=1))
    target = draw(st.integers(min_value=0))
    amount = draw(st.integers(1, balance))
    return balance, target, amount
# endregion


# region conservation
@given(transfers())
def test_transfer_conserves_money(data: tuple[int, int, int]) -> None:
    a, b, amount = data
    source, target = BankAccount(a), BankAccount(b)
    source.transfer(target, amount)
    assert source.balance + target.balance == a + b
    assert target.balance - b == amount
    assert min(source.balance, target.balance) >= 0
# endregion


@given(st.integers(0), st.integers(0), st.integers(1))
def test_overdraft_is_atomic(a: int, b: int, extra: int) -> None:
    source, target = BankAccount(a), BankAccount(b)
    with pytest.raises(InsufficientFunds):
        source.transfer(target, a + extra)
    assert (source.balance, target.balance) == (a, b)


@given(st.integers(max_value=0) | st.floats() | st.booleans())
def test_invalid_amounts_are_atomic(amount: int | float) -> None:
    source, target = BankAccount(20), BankAccount(3)
    for operation in (source.deposit, source.withdraw):
        with pytest.raises(ValueError):
            operation(amount)  # type: ignore[arg-type]
        assert source.balance == 20
    with pytest.raises(ValueError):
        source.transfer(target, amount)  # type: ignore[arg-type]
    assert (source.balance, target.balance) == (20, 3)


def test_self_transfer_is_rejected() -> None:
    account = BankAccount(5)
    with pytest.raises(ValueError):
        account.transfer(account, 2)
    assert account.balance == 5
