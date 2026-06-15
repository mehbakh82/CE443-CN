# Variables
CLIENT_SCRIPT = client.py
SERVER_SCRIPT = server.py
PYTHON = python3
VENV_DIR = .venv
PIP = $(VENV_DIR)/bin/pip
ACTIVATE = source $(VENV_DIR)/bin/activate
REQUIREMENTS = requirements.txt

# Rules
all: setup build

setup: $(VENV_DIR)/bin/activate

$(VENV_DIR)/bin/activate: 
	@echo "Setting up virtual environment..."
	python3 -m venv $(VENV_DIR)
	$(PIP) install -U pip
	$(PIP) install -r $(REQUIREMENTS)

build:
	@echo "Build complete. Ready to run."

run-server:
	@echo "Starting server..."
	$(PYTHON) $(SERVER_SCRIPT)

run-client:
	@echo "Starting client..."
	$(PYTHON) $(CLIENT_SCRIPT)

test:
	@echo "Running client and server for testing..."
	@make -j 2 run-server run-client

clean:
	@echo "Cleaning up..."
	rm -rf $(VENV_DIR)
	rm -f *.pyc
	rm -rf __pycache__

.PHONY: all setup build run-server run-client test clean
