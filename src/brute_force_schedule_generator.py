from itertools import product
from schedule_generator import ScheduleGenerator
from schedule import Schedule
import schedule_scorer as scorer
from typing import override


class BruteForceScheduleGenerator(ScheduleGenerator):

    @override
    def generate_schedule(self, courses, scoring_prefs):
        if not courses:
            return None

        # verify every course exposes at least one group
        for course in courses:
            if not course.groups:
                return None

        groups_per_course = [course.groups for course in courses]

        best_schedule = None
        best_score = float("inf")

        # brute-force every possible combination
        for combination in product(
            *groups_per_course
        ):  # enumerate all group combinations
            schedule = Schedule()
            valid = True

            # attempt to build a valid schedule
            for group in combination:
                if not schedule.add_group(group):
                    valid = False
                    break

            if not valid:
                continue

            # evaluate the current schedule
            score = scorer.score_schedule(schedule, scoring_prefs)

            # keep the best scoring option
            if score < best_score:
                best_score = score
                best_schedule = schedule

        return best_schedule
