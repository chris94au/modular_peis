Markdown

# PEIS Web Research Engine

A production-ready, highly independent web research module designed for the Personal Epistemic Information System (PEIS), fully usable as a standalone library in any Python 3.12+ project.

## Features

- **Modular Architecture**: Clean separation between domain contracts, search providers, parsing layers, and execution engine.
- **Configurable Search Providers**: Supports Mock providers, RSS/Atom feeds, and direct HTML target scraping.
- **Robust Parsing**: Built-in HTML cleaner (stripping scripts/styles) and XML/RSS feed normalizer.
- **Type-Safe**: Full Pydantic v2 data validation and complete type hints.

## Installation

```bash
pip install .
# Or for development with test dependencies:
pip install .[dev]
