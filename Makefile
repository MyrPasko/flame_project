PYTHON ?= python3
VENV_DIR ?= .venv
VENV_PYTHON := $(VENV_DIR)/bin/python
VENV_FLAME := $(VENV_DIR)/bin/flame_project
INSTALL_STAMP := $(VENV_DIR)/.installed

.PHONY: venv install run hot cold cuprum list help clean

venv: $(VENV_PYTHON)

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV_DIR)

$(INSTALL_STAMP): $(VENV_PYTHON) pyproject.toml setup.py README.md \
	flame_project/__init__.py flame_project/__main__.py flame_project/main.py \
	flame_project/animations/__init__.py flame_project/animations/base.py flame_project/animations/fire.py \
	flame_project/utils/__init__.py flame_project/utils/terminal.py
	$(VENV_PYTHON) -m pip install -e . --no-build-isolation
	touch $(INSTALL_STAMP)

install: $(INSTALL_STAMP)

run: $(INSTALL_STAMP)
	$(VENV_FLAME) fire

hot: $(INSTALL_STAMP)
	$(VENV_FLAME) fire --palette hot

cold: $(INSTALL_STAMP)
	$(VENV_FLAME) fire --palette cold

cuprum: $(INSTALL_STAMP)
	$(VENV_FLAME) fire --palette cuprum

list: $(INSTALL_STAMP)
	$(VENV_FLAME) --list

help: $(INSTALL_STAMP)
	$(VENV_FLAME) --help

clean:
	rm -rf $(VENV_DIR) build dist *.egg-info
