import pytest

from bank import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


def test_deposit_uses_fixture(account):
    account.deposit(25)
    assert account.balance == 125


def test_withdraw_uses_a_fresh_fixture(account):
    account.withdraw(40)
    assert account.balance == 60