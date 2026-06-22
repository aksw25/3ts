# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

`3ts` is a Python 3.9+ project managed with [uv](https://docs.astral.sh/uv/). The virtual environment lives in `.venv/`.

## Commands

```bash
# Run the project
uv run python main.py

# Add a dependency
uv add <package>

# Install dependencies (syncs .venv from uv.lock)
uv sync
```
