from schedule_scorer import score_schedule
from schedule_generator import ScheduleGenerator
from math import exp
import random
from copy import deepcopy

COOLING_RATE = 0.95
COOLING_STAGES = 100
INITIAL_TEMPERATURE = 100
ITERATIONS = 300


class SimulatedAnnealingScheduleGenerator(ScheduleGenerator):

    def generate_schedule(self, courses, initial_schedule, scoring_prefs=None):
        if not courses or initial_schedule is None:
            return None

        best_schedule = initial_schedule
        best_score = score_schedule(initial_schedule, scoring_prefs)
        current_temperature = INITIAL_TEMPERATURE

        for _ in range(COOLING_STAGES):
            for _ in range(ITERATIONS):
                # generate a neighbor schedule
                neighbor_schedule = self._generate_neighbor(best_schedule, courses)

                if neighbor_schedule is None:
                    continue

                neighbor_score = score_schedule(neighbor_schedule, scoring_prefs)
                score_diff = best_score - neighbor_score

                if score_diff >= 0:
                    # best solution found so far
                    best_schedule = neighbor_schedule
                    best_score = neighbor_score
                else:
                    # accept with some probability
                    acceptance_probability = exp(score_diff / current_temperature)
                    if random.random() < acceptance_probability:
                        best_schedule = neighbor_schedule
                        best_score = neighbor_score

            current_temperature *= COOLING_RATE

        return best_schedule

    def _generate_neighbor(self, schedule, courses):
        neighbor = deepcopy(schedule)  # copy the current schedule

        # pick a random course to modify
        course_to_modify = random.choice(courses)
        if not course_to_modify.groups:
            return None

        # remove the current group for the selected course
        current_group = schedule.get_group_for_course(course_to_modify.code)
        if current_group:
            neighbor.remove_group(current_group)

        # select a new random group for the course
        new_group = random.choice(course_to_modify.groups)
        if current_group == new_group or not neighbor.add_group(new_group):
            return None

        return neighbor
