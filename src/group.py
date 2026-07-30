from dataclasses import dataclass
from time_slot import TimeSlot


@dataclass
class Group:
    id: int  # e.g., 1, 2
    course_code: str  # e.g., 'CI0110', 'MA1005'
    course_name: str  # e.g., 'Introducción a la Computación'
    professors: list[str]
    slots: list[TimeSlot]  # e.g., sections like L-J or K-V

    def conflicts_with(self, other: "Group") -> bool:
        if self.course_code == other.course_code:
            return True

        for slot1 in self.slots:
            for slot2 in other.slots:
                if slot1.overlaps(slot2):
                    return True

        return False
