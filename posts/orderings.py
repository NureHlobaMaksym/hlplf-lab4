from posts.enums import PostOrderingField, SortDirection


def build_ordering_values():
    return tuple(PostOrderingField.values)


def build_ordering_clause(field: str, direction: str) -> str:
    if direction == SortDirection.DESC:
        return f"-{field}"
    return field


def is_valid_ordering_field(value: str) -> bool:
    return value in PostOrderingField.values


def is_valid_ordering_direction(value: str) -> bool:
    return value in SortDirection.values
