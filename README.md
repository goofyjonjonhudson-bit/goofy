
# Claude API Python Wrapper

A lightweight, beginner-friendly Python wrapper around the official Anthropic SDK that manages multi-turn conversation history and error handling.

## Features
- **Automatic conversation memory:** Tracks user and assistant messages across turns.
- **Custom system prompts:** Easily configure Claude's role or tone on initialization.
- **Safe error recovery:** Rolls back failed turns so conversation history never breaks.

## Quick Start

1. Install the Anthropic SDK:
   ```bash
   pip install -r requirements.txt
