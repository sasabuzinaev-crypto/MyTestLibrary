.ONESHELL:

VENV   ?= .venv
PYTHON := $(VENV)/bin/python
PIP    := $(PYTHON) -m pip

.PHONY: install test build clean

$(PYTHON):
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip

install: $(PYTHON)
	$(PIP) install -e .

test: $(PYTHON)
	$(PYTHON) -m pytest

build: $(PYTHON)
	$(PYTHON) -m build

clean:
	rm -rf build dist *.egg-info $(VENV)
