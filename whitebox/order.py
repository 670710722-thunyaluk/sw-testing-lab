
def calcRentalFee(dvds, customer):
    total = 0

    for i in range(len(dvds)):
        total += dvds[i].price

    if len(dvds) > 10:
        total *= 0.8
    elif len(dvds) > 5:
        total *= 0.9

    if customer.isPremium():
        total *= 0.9

    return total
