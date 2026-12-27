
from order import calcRentalFee


class Dvd:
    def __init__(self, price):
        self.price = price


class Customer:
    def __init__(self, premium):
        self.premium = premium

    def isPremium(self):
        return self.premium


def test_dvds_length_11():
    dvds = [Dvd(100) for i in range(11)]
    customer = Customer(False)

    assert calcRentalFee(dvds, customer) == 880


def test_dvds_length_6():
    dvds = [Dvd(100) for i in range(6)]
    customer = Customer(False)

    assert calcRentalFee(dvds, customer) == 540


def test_dvds_length_11_premium():
    dvds = [Dvd(100) for i in range(11)]
    customer = Customer(True)

    assert calcRentalFee(dvds, customer) == 792


def test_dvds_length_6_premium():
    dvds = [Dvd(100) for i in range(6)]
    customer = Customer(True)

    assert calcRentalFee(dvds, customer) == 486


