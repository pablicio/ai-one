import pytest

from trueup.member_id import InvalidMemberId, check_id, normalize_id


@pytest.mark.parametrize("written", ["060.419.765-98",
                                     "6041976598"])
def test_normalizes_any_writing(written):
    assert normalize_id(written) == "06041976598"


def test_check_id_valid():
    assert check_id("060.419.765-98") == "06041976598"


@pytest.mark.parametrize("wrong", ["060.419.765-99",
                                    "060.419.765-9O", "123"])
def test_check_id_refuses(wrong):
    with pytest.raises(InvalidMemberId):
        check_id(wrong)
