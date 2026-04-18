from ....guards import Guard, ImmutableCheck

__all__ = ["Group"]


class Group:
    order = Guard[int](int, ImmutableCheck())
    name = Guard[str](str, ImmutableCheck())
    elements = Guard[list[str]](list, ImmutableCheck())

    def __init__(self, order: int, name: str) -> None:
        self.order = order
        self.name = name
        self.elements = []

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Group) and self.order == other.order and self.name == other.name

    def add_element(self, element: str) -> None:
        if element not in self.elements:
            self.elements.append(element)

    def merge_elements(self, elements: list[str]) -> None:
        self.elements.extend([el for el in elements if el not in set(self.elements)])

    def delete_elements(self, elements: list[str]) -> None:
        for element in elements:
            self.elements.remove(element)
