# Configuration
PYTHON := python3
SCRIPT := dns_server.py
HOSTS_FILE := /etc/myhosts
PORT := 5353

# Default target
.PHONY: all
all: run

# Run the DNS server
.PHONY: run
run:
	@if [ -f $(HOSTS_FILE) ]; then \
		echo "Starting DNS server on port $(PORT)..."; \
		$(PYTHON) $(SCRIPT); \
	else \
		echo "Error: Hosts file $(HOSTS_FILE) not found!"; \
		exit 1; \
	fi

# Test the server using `dig`
.PHONY: test
test:
	@echo "Testing DNS server using dig..."
	@dig @127.0.0.1 -p $(PORT) example.com

# Clean logs or temporary files
.PHONY: clean
clean:
	@echo "Cleaning up temporary files..."
	@rm -f *.log *.tmp

# Install dependencies (if needed)
.PHONY: install
install:
	@echo "Ensuring Python dependencies are met..."
	@$(PYTHON) -m ensurepip --upgrade
	@$(PYTHON) -m pip install --upgrade pip

# Help target to describe commands
.PHONY: help
help:
	@echo "Makefile for DNS Resolver Project"
	@echo "Usage:"
	@echo "  make run       - Run the DNS server"
	@echo "  make test      - Test the server using dig"
	@echo "  make clean     - Clean up temporary files"
	@echo "  make install   - Install dependencies (if required)"
	@echo "  make help      - Display this help message"
