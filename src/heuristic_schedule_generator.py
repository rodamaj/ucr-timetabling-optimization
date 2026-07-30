from schedule_generator import ScheduleGenerator
from schedule import Schedule
import schedule_scorer as score
import random
from copy import deepcopy
import math

ITERATIONS = 10


class HeuristicScheduleGenerator(ScheduleGenerator):

    def generate_schedule(self, courses, scoring_prefs=None):
        if not courses:
            return None

        best_schedule = None
        best_score = float("inf")
        restart = 0

        for _ in range(ITERATIONS):
            max_backtraks = 0
            courses_sorted = sorted(
                courses, key=lambda c: (-self.rigidity_score(c), random.random())
            )
            i = 0
            schedule = Schedule()
            while i < len(courses_sorted):
                course = courses_sorted[i]
                best_group, _ = self.best_group_by_marginal_score(
                    schedule, course, scoring_prefs
                )
                if best_group is not None:
                    schedule.add_group(best_group)
                    i += 1
                    restart = 0
                else:
                    max_backtraks += 1
                    if restart == 1 or max_backtraks > 6:
                        break
                    if schedule.groups:
                        last = schedule.groups[-1]
                        schedule.remove_group(last)

                    prev = courses_sorted.pop(i - 1)
                    courses_sorted.insert(i, prev)
                    i -= 1
                    restart = 1
            complete = all(
                schedule.get_group_for_course(c.code) is not None for c in courses
            )
            if not complete:
                continue

            current_score = score.score_schedule(schedule, scoring_prefs)
            if current_score < best_score:
                best_score = current_score
                best_schedule = deepcopy(schedule)
        return best_schedule

    def rigidity_score(self, course):
        group = course.groups[0]
        groups_count = len(course.groups)
        course_duration = sum(slot.end_time - slot.start_time for slot in group.slots)
        rigidity = course_duration / groups_count
        return rigidity

    def best_group_by_marginal_score(self, schedule, course, scoring_prefs=None):
        baseline = score.score_schedule(schedule, scoring_prefs)
        best_group = None
        best_delta = math.inf

        current = schedule.get_group_for_course(course.code)
        if current:
            schedule.remove_group(current)

        for group in course.groups:
            if not schedule.add_group(group):
                continue
            new_score = score.score_schedule(schedule, scoring_prefs)
            delta = new_score - baseline

            if delta < best_delta:
                best_delta = delta
                best_group = group
            schedule.remove_group(group)

        if current:
            schedule.add_group(current)

        return best_group, best_delta
