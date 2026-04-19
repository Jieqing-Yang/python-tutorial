# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

- Install dependencies: `pip install notebook ipykernel` (if not using venv) or `python -m venv .venv` followed by `.\.venv\Scripts\Activate.ps1` and `pip install notebook ipykernel` (if using venv)
- Run a Python file: `python path/to/file.py`
- Open Jupyter Notebook: Use the VS Code Jupyter extension to open and run `.ipynb` files. Make sure to select the correct Python interpreter/kernel.

## Architecture & Structure

This repository is a beginner Python tutorial course containing 8 chapters.

- **Course Structure**: Each chapter is contained in a numbered directory (e.g., `01_你好_Python`, `02_变量与数据类型`).
- **Chapter Files**: Each chapter typically contains 4 files:
  - `章节讲解.md`: Markdown file explaining the core concepts of the chapter.
  - `互动讲义.ipynb`: Jupyter Notebook with interactive examples and explanations.
  - `填空练习.py`: A Python file with fill-in-the-blank exercises marked with `# TODO`.
  - `常见报错解析.md`: A markdown file explaining common errors beginners might encounter in that chapter.
- **Root Files**:
  - `项目说明.md`: The main README/course guide, explaining how to set up the environment (VS Code, Python, Jupyter) and how to use the course materials.

## Development Context

- This is an educational project aimed at absolute beginners.
- Code should be simple, well-commented in Chinese, and easy to understand.
- When assisting users with this codebase, keep in mind they may be learning Python for the first time. Explanations should be patient and clear.
- The primary language for documentation and comments is Chinese.