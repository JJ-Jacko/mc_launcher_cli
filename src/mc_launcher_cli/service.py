from dataclasses import fields
from dataclasses import is_dataclass
from typing import List

from tabulate import tabulate


def print_table[T](
        items: List[T],
        column_order: tuple[str, ...] | None = None,
):
    """
    Arguments:
        items: A list of same type dataclass instances with fields.
        column_order: A tuple contains every dataclass field exactly once.
    """
    if not items:
        return

    first = items[0]
    if not is_dataclass(first):
        raise TypeError("parameter `items` need a list of dataclass instances.")

    if any(type(item) is not type(first) for item in items):
        raise TypeError("parameter `items` need a list of same type dataclass instances.")

    field_names = [field.name for field in fields(first)]
    if column_order is None:
        headers = field_names
    else:
        if (any([
            len(column_order) != len(field_names),
            set(column_order) != set(field_names)
        ])):
            raise ValueError("parameter `column_order` must contains every dataclass field exactly once.")
        headers = list(column_order)

    if not headers:
        raise TypeError("parameter `items` need a list of dataclass instances with fields.")

    rows = []
    for item in items:
        row = []
        for header in headers:
            value = getattr(item, header)
            row.append("-" if value is None or value == "" else str(value))
        rows.append(row)
        
    print(tabulate(rows, headers=headers))
