# Wikipedia Speedrunner Bot

**Disclaimer: This README was written by an LLM based on the provided code.**

## Overview
This project implements a bot that attempts to "speedrun" Wikipedia, navigating from a starting page to a target page using only the links available on the current page. It uses semantic embeddings to choose the most relevant link at each step.

## Features
- **Semantic Navigation**: Uses `ollama` with `bge-m3` embeddings to calculate cosine similarity between available links and the target.
- **Context-Aware**: Extracts surrounding text of links to improve embedding accuracy.
- **Visualization**: Optional Selenium integration to watch the bot navigate in a real browser.
- **CLI Interface**: Simple command-line interface for interaction.

## Installation
1.  Ensure you have Python installed.
2.  Install dependencies:
    ```bash
    uv sync
    ```
3.  Install Ollama and pull the embedding model:
    ```bash
    ollama pull bge-m3
    ```

## Usage
Run the CLI:
```bash
uv run cli.py
```
Follow the prompts to enter the start and end URLs.

## Rules
1.  The bot must start at the given Start URL.
2.  It can only click links present on the current page.
3.  It cannot go back to previously visited pages.
