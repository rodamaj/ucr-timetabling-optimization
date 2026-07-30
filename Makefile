VENV := venv

ifeq ($(OS),Windows_NT)
SYSTEM_PYTHON := python
PYTHON := $(VENV)/Scripts/python.exe
else
SYSTEM_PYTHON := python3
PYTHON := $(VENV)/bin/python
endif

.PHONY: setup run clean help

setup:
	$(SYSTEM_PYTHON) -m venv $(VENV)
	$(PYTHON) -m pip install --requirement requirements.txt

run:
	$(PYTHON) src/main.py

clean:
	find src -type f -name "*.pyc" -delete
	find src -type d -name "__pycache__" -prune -exec rm -rf {} +

help:
	@echo "Available commands:"
	@echo "  make setup  Create venv and install requirements"
	@echo "  make run    Run the application with venv"
	@echo "  make clean  Remove generated temporary files"
	@echo "  make help   Show this help"
