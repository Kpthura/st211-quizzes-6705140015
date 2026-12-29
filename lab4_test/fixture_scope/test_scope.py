import pytest


@pytest.fixture(scope="function")
def fresh_label():
    return {"value": "new"}


@pytest.fixture(scope="module")
def module_configuration():
    return {"region": "asia", "currency": "THB"}


@pytest.fixture(scope="session")
def supported_roles():
    return ("viewer", "editor", "admin")


def test_function_fixture_has_expected_value(fresh_label):
    assert fresh_label["value"] == "new"


def test_module_fixture_is_shared_configuration(module_configuration):
    assert module_configuration["currency"] == "THB"


def test_session_fixture_contains_roles(supported_roles):
    assert "admin" in supported_roles