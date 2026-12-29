import pytest

from bank import BankAccount


@pytest.fixture
def account_factory():
    created = []

    def make_account(owner="Guest", balance=0):
        account = BankAccount(owner, balance)
        created.append(account)
        return account

    return make_account


def test_factory_creates_custom_account(account_factory):
    account = account_factory(owner="Min", balance=250)
    assert account.owner == "Min"
    assert account.balance == 250


def test_factory_can_create_multiple_accounts(account_factory):
    first = account_factory("A", 10)
    second = account_factory("B", 20)
    assert first is not second
    assert [first.balance, second.balance] == [10, 20]