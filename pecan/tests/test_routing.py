import pytest
from pytest import raises

from pecan.routing import find_object, PecanNotFound


def test_none_object_not_found():
    with pytest.raises(PecanNotFound):
        find_object(None, [], [], None)


def test_empty_remainder_not_found():
    handlers = []
    with pytest.raises(PecanNotFound):
        find_object({}, [], handlers, None)


@pytest.mark.parametrize("remainder", [['x'], [''], ['a', 'b']])
def test_missing_child_not_found(remainder):
    handlers = []
    with pytest.raises(PecanNotFound):
        find_object({}, remainder, handlers, None)
