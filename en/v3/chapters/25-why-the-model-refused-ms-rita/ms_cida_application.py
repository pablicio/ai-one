"""Ms. Cida's March application, ready for the model."""
from risk.target import portfolio
from risk.data import with_features
from risk.purpose import with_debt


def ms_cida_application():
    book = portfolio()
    application = book[book["customer_id"] == "C00000"].tail(1)
    return with_debt(with_features(application))
