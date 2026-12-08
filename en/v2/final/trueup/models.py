"""The types of the true-up."""
from dataclasses import dataclass, field

from trueup.calculation import credit
from trueup.member_id import normalize_id


@dataclass
class Member:
    """A member: the member ID is the identity."""
    member_id: str
    name: str = field(compare=False)
    kind: str = field(compare=False)
    plant: str = field(compare=False)
    share_pct: float = field(compare=False)
    status: str = field(compare=False, default="Active")

    def __post_init__(self):
        self.member_id = normalize_id(self.member_id)
        if not 0 <= self.share_pct <= 100:
            raise ValueError(f"share outside 0 to 100%: "
                             f"{self.share_pct}")

    def credit(self, generation):
        return credit(generation, self.share_pct)


@dataclass
class Reading:
    """A 5-minute reading from an inverter."""
    plant: str
    inverter: str
    start: str
    kwh: float
