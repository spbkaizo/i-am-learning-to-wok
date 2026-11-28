PY ?= .venv/bin/python
export RL_invariant = 1

.PHONY: pdfs check
pdfs:
	@for f in recipes/src/*.py; do case $$f in */card_common.py|*/qa.py|*/lint.py) continue;; esac; $(PY) $$f >/dev/null || exit 1; done

check: pdfs
	$(PY) recipes/src/qa.py
	$(PY) recipes/src/lint.py
