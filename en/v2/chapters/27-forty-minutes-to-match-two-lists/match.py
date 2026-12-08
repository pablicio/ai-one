"""Two ways of summing each member's usage."""


def by_list(ids, rows):
    """For each member, walk every row."""
    totals = []
    for member_id in ids:
        total = 0.0
        for row_id, kwh in rows:
            if row_id == member_id:
                total += kwh
        totals.append(total)
    return totals


def by_dictionary(ids, rows):
    """A single pass over the rows, summing in a dictionary."""
    total = dict.fromkeys(ids, 0.0)
    for row_id, kwh in rows:
        if row_id in total:
            total[row_id] += kwh
    return [total[member_id] for member_id in ids]
