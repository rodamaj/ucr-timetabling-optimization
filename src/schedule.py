from group import Group


DAY_ORDER = ["L", "K", "M", "J", "V", "S", "D"]


class Schedule:

    def __init__(self):
        self.__groups = []

    def __eq__(self, other: object) -> bool:
        return self.__groups == other.__groups if isinstance(other, Schedule) else False

    @property
    def groups(self):
        return self.__groups

    def get_group_for_course(self, course_code: str) -> Group | None:
        for group in self.__groups:
            if group.course_code == course_code:
                return group
        return None

    def add_group(self, group: Group) -> bool:
        for existing_group in self.__groups:
            if existing_group.conflicts_with(group):
                return False

        self.__groups.append(group)
        return True

    def remove_group(self, group: Group) -> bool:
        if group in self.__groups:
            self.__groups.remove(group)
            return True
        return False

    def display(self) -> str:
        day_schedule_map = self.get_day_schedule_map()

        # display grouped by day
        for day in day_schedule_map.keys():
            print(f"{day.upper()}:")
            slots = sorted(day_schedule_map[day])
            for start, end, code, name, gid, professors in slots:
                time_range = f"{start:02d}:00 - {(end - 1):02d}:50"
                assigned_group = f"{code} {name} (Grupo {gid})"
                professor_names = [professor.full_name() for professor in professors]
                assigned_professors = f"Profesor{'' if len(professors) == 1 else 'es'}: {', '.join(professor_names)}"
                print(f"  {time_range}  |  {assigned_group} - {assigned_professors}")
        print()

    def get_day_schedule_map(self):
        day_schedule_map = {}

        for group in self.__groups:
            for slot in group.slots:
                if slot.day not in day_schedule_map:
                    day_schedule_map[slot.day] = []
                day_schedule_map[slot.day].append(
                    (
                        slot.start_time,
                        slot.end_time,
                        group.course_code,
                        group.course_name,
                        group.id,
                        group.professors,
                    )
                )

        return {
            day: day_schedule_map[day] for day in DAY_ORDER if day in day_schedule_map
        }
