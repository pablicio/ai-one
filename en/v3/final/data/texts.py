"""The field "what the money is for", as the customer talks."""
from world import rng

PURPOSES = {
    "working capital": [
        "working capital", "working capital for the business",
        "business working capital", "money to keep it turning",
        "strengthen the cash", "this months cash", "pay the supplier",
        "cover the slow month", "working capital basically",
        "to keep the business running", "working capital", "help with cash",
        "buy and resell", "keep the business turning",
    ],
    "inventory": [
        "buy merchandise", "inventory", "restock",
        "buy fabric", "buy merchandise for christmas",
        "increase inventory", "merchandise for the market",
        "buy supplies", "restock merchandise",
        "inventory for summer", "buy wholesale",
    ],
    "equipment": [
        "buy a sewing machine", "new freezer",
        "card reader and counter", "barber chair",
        "buy tools", "equipment",
        "griddle and fryer",
        "replace the cart", "buy a scooter for deliveries",
        "cooler and umbrella", "dryer and flat iron",
    ],
    "remodel": [
        "remodel the stall", "remodel the shop",
        "paint the salon", "do the storefront", "work on the stall",
        "fix the roof",
        "fix up the space", "remodel the kiosk",
    ],
    "pay debt": [
        "pay off the card", "pay some late bills",
        "settle with the loan shark", "close some bills",
        "organize the debts", "pay the overdraft",
        "cover a loan", "clean up my name",
        "settle some outstanding bills",
        "pay a late electric bill",
    ],
}
WEIGHTS = {"working capital": 0.42, "inventory": 0.22,
           "equipment": 0.14, "remodel": 0.10,
           "pay debt": 0.12}


def write_purpose(category):
    """A sentence from the category, sometimes with an extra."""
    phrase = rng.choice(PURPOSES[category])
    u = rng.random()
    if u < 0.15:
        phrase = phrase.upper()
    elif u < 0.25:
        phrase = phrase + " urgent"
    elif u < 0.32:
        phrase = "its for " + phrase
    return str(phrase)
