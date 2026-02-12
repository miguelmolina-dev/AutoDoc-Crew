## Overview:
This script (`main.py`) serves as the core orchestration component for the AutoDoc-Crew system. It provides a command-line interface for users to interact with various AI agents (Technical Writer, Localization, Master Architect) and a file processor. Its primary purpose is to automate the generation of documentation for Python code, including single file documentation, directory-wide documentation (in multiple languages), and a consolidated master project README.

## Classes:
-   `TechnicalWriterAgent`: Responsible for generating detailed technical documentation for given source code, typically in English.
-   `LocalizationAgent`: Responsible for translating existing documentation from one language (e.g., English) to another (e.g., Spanish).
-   `MasterArchitectAgent`: Responsible for synthesizing multiple documentation files into a high-level, comprehensive project summary or README.
-   `FileProcessor`: Manages file system operations such such as reading file content, listing files within a directory, and saving generated documentation to specified output paths.

## Functions & Methods:

| Name | Parameters | Responsibility |
| :---------------------- | :-------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `get_project_structure` | `root_dir` (default `ROOT_DIR`)                     | Scans a given directory recursively, filtering out hidden or unnecessary folders, and returns a formatted string representing the project's directory and file structure, specifically highlighting Python files. |
| `main_menu`             | None                                                | Displays the main interactive menu to the user, outlining available documentation options, and prompts for user input to select a workflow. |
| `process_single_file`   | `processor`, `writer`, `translator`, `file_path`    | Orchestrates the full documentation lifecycle for a single Python file. It reads the file, generates English documentation using the `writer`, saves it, then translates the English documentation to Spanish using the `translator`, and saves the Spanish version. |
| `run_pipeline`          | None                                                | Initializes the necessary AI agents (`TechnicalWriterAgent`, `LocalizationAgent`, `MasterArchitectAgent`) and a `FileProcessor`. It then presents the `main_menu` to the user and executes the chosen documentation workflow, including input validation and error handling for file and directory operations. |