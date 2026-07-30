# University Timetabling Optimization — Project 2

> [!IMPORTANT]
> This repository is a standalone extraction of **Project 2** from the original
> [UCR-ECCI-MM/proyectos-indecidibles](https://github.com/UCR-ECCI-MM/proyectos-indecidibles)
> repository. The original repository is the source of this project and its history.

## Description

This project is an interactive command-line application that generates a
university schedule from courses selected by the user. It loads the available
courses, groups, professors, and meeting times from `horarios.csv`, rejects
overlapping groups, and displays the generated schedule and its statistics in
the terminal.

The application can favor morning or afternoon classes and can score schedules
according to a lunch break, gaps between classes, and the number of class days.
The prompts and generated output are currently in Spanish.

## Features

- Loads the course catalog from a CSV file.
- Accepts course codes and scheduling preferences interactively.
- Detects time conflicts between course groups.
- Provides four schedule-generation strategies:
  - exhaustive brute-force search;
  - random selection among valid schedules;
  - a randomized greedy heuristic with limited backtracking;
  - simulated annealing initialized with a heuristic schedule.
- Scores schedules using time preference, lunch-break availability, gaps, and
  number of class days.
- Prints the selected groups by day and reports summary statistics.

## Project structure

```text
.
├── .gitignore
├── Makefile
├── README.md
├── horarios.csv
├── requirements.txt
└── src
    ├── brute_force_schedule_generator.py
    ├── course.py
    ├── course_reader.py
    ├── group.py
    ├── heuristic_schedule_generator.py
    ├── main.py
    ├── professor.py
    ├── random_schedule_generator.py
    ├── schedule.py
    ├── schedule_generator.py
    ├── schedule_metrics.py
    ├── schedule_scorer.py
    ├── schedule_validator.py
    ├── simulated_annealing_schedule_generator.py
    ├── statistics_generator.py
    ├── time_slot.py
    └── timetabling_app.py
```

- `horarios.csv` is the input course catalog.
- `src/main.py` is the application entry point.
- `src/timetabling_app.py` implements the interactive workflow.
- The generator modules implement the four scheduling strategies.
- The model, validation, scoring, metrics, and CSV-reading modules support
  schedule generation and reporting.

## Requirements

- Python 3.12 or newer. The project uses `typing.override`, which was introduced
  in Python 3.12.
- GNU Make to use the provided `make` commands.

The application has no third-party Python dependencies; all imports come from
the Python standard library or this project. `requirements.txt` records this
explicitly and remains available to the standard setup workflow.

## Installation

From the repository root, create the local `venv` environment and install the
declared dependencies:

```bash
make setup
```

The `venv/` directory is excluded from Git. Make invokes the Python interpreter
inside `venv` automatically, so manual activation is not required when using
`make run`.

To activate the environment manually:

macOS or Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

## Running the application

After setup, run:

```bash
make run
```

The application asks for:

1. A morning, afternoon, or neutral time preference.
2. Whether to preserve a lunch hour.
3. Whether to minimize gaps between classes.
4. Whether to minimize the number of class days.
5. Course codes from `horarios.csv`; enter `done` to finish the selection.
6. A generator: `brute`, `random`, `heuristic`, or `sa`.

The generated schedule and its statistics are printed to the terminal. If the
selected courses cannot produce a valid schedule, the application reports that
no schedule could be generated.

Available maintenance commands:

```bash
make clean
make help
```

## Credits

Created by:

- Josué Amador
- Isaías Alfaro
- Anthony Sánchez

Thanks to Professor Maureen Murillo for her guidance.
