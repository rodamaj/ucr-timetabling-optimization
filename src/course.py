from dataclasses import dataclass
from group import Group


@dataclass
class Course:
    code: str  # 'CI0110', 'MA1005', etc.
    name: str  # 'Introducción a la Computación', 'Ecuaciones Diferenciales', etc.
    groups: list[Group]  # L-J, K-V, etc.
