from professor import Professor
from time_slot import TimeSlot
from course import Course
from group import Group
import csv
from typing import Dict


def parse_time_slot(text: str) -> TimeSlot:
    """
    Receives something like: 'L 10-12' and returns TimeSlot(day='L', start=10, end=12)
    """

    text = text.strip()
    day, hours = text.split(maxsplit=1)
    start, end = hours.split("-")
    return TimeSlot(day=day, start_time=int(start), end_time=int(end))


def load_courses_from_csv(path: str) -> Dict[str, Course]:
    courses: Dict[str, Course] = {}

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            course_name = row["Curso"].strip()
            code = row["Sigla"].strip()
            group_number = row["Grupo"].strip()
            professors = row["Profesor"].strip().split(";")
            timeslots_raw = row["Horario"].strip()

            # there can be multiple time slots separated by ;
            timeslots = []
            if timeslots_raw:
                for part in timeslots_raw.split(";"):
                    part = part.strip()
                    if part:
                        timeslots.append(parse_time_slot(part))

            # create the course if it does not exist
            if code not in courses:
                courses[code] = Course(name=course_name, code=code, groups=[])

            # create the group and add it to the course
            group = Group(
                id=group_number,
                course_code=code,
                course_name=course_name,
                professors=[
                    Professor(
                        last_name=p.split()[0], first_name=" ".join(p.split()[1:])
                    )
                    for p in professors
                ],
                slots=timeslots,
            )
            courses[code].groups.append(group)

    return courses
