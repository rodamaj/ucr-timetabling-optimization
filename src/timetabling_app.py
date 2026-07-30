import os
from brute_force_schedule_generator import BruteForceScheduleGenerator
from course_reader import load_courses_from_csv
from heuristic_schedule_generator import HeuristicScheduleGenerator
from random_schedule_generator import RandomScheduleGenerator
from simulated_annealing_schedule_generator import SimulatedAnnealingScheduleGenerator
from statistics_generator import display_statistics
from schedule_scorer import ScoringPreferences


class TimetablingApp:

    def run(self):
        print("Generador de Horarios Universitarios")
        print("-" * 60)

        print("Cargando cursos...")
        route = os.path.join(os.path.dirname(__file__), "../horarios.csv")
        all_courses = load_courses_from_csv(route)
        scoring_prefs = ScoringPreferences()

        while True:
            pref = (
                input(
                    "Indique su preferencia de horario (am/pm) o n si no tiene preferencias: "
                )
                .strip()
                .lower()
            )
            if pref in ["am", "pm", "n"]:
                break
            print("Por favor ingresa 'am', 'pm' o 'n'.")

        scoring_prefs.time_preference = None if pref == "n" else pref

        while True:
            resp = input("¿Desea tener una hora de almuerzo? (s/n): ").strip().lower()
            if resp in ["s", "n"]:
                scoring_prefs.enable_lunch_break = resp == "s"
                break
            print("Por favor ingresa 's' o 'n'.")

        while True:
            resp = (
                input("¿Desea minimizar el número de cajones (gaps)? (s/n): ")
                .strip()
                .lower()
            )
            if resp in ["s", "n"]:
                scoring_prefs.enable_gaps = resp == "s"
                break
            print("Por favor ingresa 's' o 'n'.")

        while True:
            resp = (
                input("¿Desea minimizar el número de días de clases? (s/n): ")
                .strip()
                .lower()
            )
            if resp in ["s", "n"]:
                scoring_prefs.enable_days = resp == "s"
                break
            print("Por favor ingresa 's' o 'n'.")

        courses = []
        while True:
            course = (
                input(
                    "Ingrese el código de un curso a agregar (sin guion) o 'done' sin comillas para terminar: "
                )
                .strip()
                .upper()
            )
            if course == "DONE":
                break
            elif course in all_courses.keys():
                courses.append(all_courses[course])
                print(f"Curso agregado: {all_courses[course].name}")
            else:
                print("Lo sentimos, el curso no está registrado.")
        while True:
            generator = (
                input(
                    "Seleccione el generador de horarios (brute/random/heuristic/sa): "
                )
                .strip()
                .lower()
            )
            if generator in ["brute", "random", "heuristic", "sa"]:
                break
            print("Por favor ingresa 'brute', 'random', 'heuristic' o 'sa'.")
        if generator == "brute":
            print("\nBuscando el mejor horario...")
            best_schedule = BruteForceScheduleGenerator().generate_schedule(
                courses, scoring_prefs
            )
        elif generator == "random":
            print("\nGenerando un horario aleatorio...")
            best_schedule = RandomScheduleGenerator().generate_schedule(courses)
        elif generator == "heuristic":
            print("\nGenerando un horario heurístico...")
            best_schedule = HeuristicScheduleGenerator().generate_schedule(
                courses, scoring_prefs
            )
        else:
            print("\nGenerando un horario con recocido simulado...")
            initial_schedule = HeuristicScheduleGenerator().generate_schedule(
                courses, scoring_prefs
            )
            best_schedule = SimulatedAnnealingScheduleGenerator().generate_schedule(
                courses, initial_schedule, scoring_prefs
            )
        if best_schedule is None:
            print(
                "No se pudo generar un horario con los cursos seleccionados y las restricciones dadas."
            )
            return
        print("\nHorario generado:\n")
        best_schedule.display()
        display_statistics(best_schedule, scoring_prefs)
