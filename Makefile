PY ?= .venv/bin/python
export RL_invariant = 1

.PHONY: all pdfs binder previews check
all: pdfs binder previews

pdfs:
	$(PY) recipes/src/build_cards.py >/dev/null
	$(PY) recipes/src/shopping_list.py >/dev/null
	$(PY) recipes/src/conversion_chart.py >/dev/null

binder: pdfs
	$(PY) recipes/src/binder.py

previews: binder
	$(PY) recipes/src/previews.py
	$(PY) recipes/src/pages.py

check: binder
	$(PY) recipes/src/qa.py
	$(PY) recipes/src/lint.py
