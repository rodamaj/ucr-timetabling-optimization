from itertools import product
import random
from typing import override
from schedule_generator import ScheduleGenerator
from schedule import Schedule


class RandomScheduleGenerator(ScheduleGenerator):

    @override
    def generate_schedule(self, courses):
        if not courses:
            return None

        schedules = []
        groups_per_course = [course.groups for course in courses]

        for combination in product(*groups_per_course):
            schedule = Schedule()
            valid = True

            for group in combination:
                if not schedule.add_group(group):
                    valid = False
                    break

            if not valid:
                continue

            schedules.append(schedule)
        return random.choice(schedules) if schedules else None
