.PHONY: install dev

install:
	uv sync

dev:
	uvx --refresh --env-file .env --from "langgraph-cli[inmem]" --with-editable . --python 3.12 langgraph dev --no-browser --allow-blocking