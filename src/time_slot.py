from dataclasses import dataclass


@dataclass
class TimeSlot:
    day: str  # 'M', 'K', etc.
    start_time: int  # 7, 8, ..., 23
    end_time: int  # 7, 8, ..., 23

    def overlaps(self, other: "TimeSlot") -> bool:
        if self.day != other.day:
            return False

        return self.end_time > other.start_time and self.start_time < other.end_time
