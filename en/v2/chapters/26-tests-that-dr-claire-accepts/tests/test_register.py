from trueup.reading import read_register
from trueup.cleaning import normalized_id


def test_every_normalized_id_has_eleven_digits():
    ids = normalized_id(read_register()["Member ID"])
    assert ids.str.fullmatch(r"\d{11}").all()
