# Makefile para proyecto Python

# Variables
PYTHON = python3
MAIN_FILE = src/main.py

# Comandos principales
.PHONY: run clean help

# Ejecutar la aplicación
run:
	@echo "Ejecutando aplicación..."
	$(PYTHON) $(MAIN_FILE)

# Limpiar archivos temporales
clean:
	@echo "Limpiando archivos temporales..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "parser.out" -delete
	find . -type f -name "parsetab.py" -delete

# Mostrar ayuda
help:
	@echo "Comandos disponibles:"
	@echo "  make run   - Ejecutar la aplicación"
	@echo "  make clean - Limpiar archivos temporales"
	@echo "  make help  - Mostrar esta ayuda"
