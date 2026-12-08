"""The member register, from the spreadsheet to objects."""
from openpyxl import load_workbook

from trueup.models import Member


def read_members(path):
    """Every row of the Members sheet, as Member."""
    sheet = load_workbook(path)["Members"]
    rows = list(sheet.iter_rows(values_only=True))[1:]
    return [Member(member_id=r[2], name=r[1], kind=r[3],
                   plant=r[4], share_pct=r[5], status=r[7])
            for r in rows]
