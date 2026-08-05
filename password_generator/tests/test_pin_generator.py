import pytest

from src.main import PinGenerator


def test_generate_returns_default_length():
    pin = PinGenerator().generate()
    assert len(pin) == 4

def test_generate_returns_pin_with_requested_length():
    pin = PinGenerator(length=8).generate()
    assert len(pin) == 8

def test_constructor_raises_value_error_for_length_less_than_4():
    with pytest.raises(ValueError):
        PinGenerator(length=3)

def test_generate_returns_only_digits():
    pin = PinGenerator(5).generate()
    assert pin.isdigit()
