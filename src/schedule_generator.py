from abc import ABC, abstractmethod


class ScheduleGenerator(ABC):

    @abstractmethod
    def generate_schedule(self, courses, time_preference=None, initial_schedule=None):
        """Generates and returns a schedule based on the given courses and preferences."""
        pass
