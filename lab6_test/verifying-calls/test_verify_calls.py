from unittest.mock import Mock

def test_was_called():
    mock = Mock()
    mock.save()
    mock.save.assert_called()
# This test checks if the save() method was called at least once.

def test_was_called_once():
    mock = Mock()
    mock.save()
    mock.save.assert_called_once()
# we want to verify that the save() method was called exactly once. 
# If it was called more than once or not at all, the test will fail.