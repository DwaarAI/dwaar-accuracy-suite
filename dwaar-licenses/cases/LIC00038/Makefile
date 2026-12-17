check-licenses:
	scancode -l --json-pp licenses.json src
	python3 tools/gate.py licenses.json --deny GPL-3.0-only --deny AGPL-3.0-only
