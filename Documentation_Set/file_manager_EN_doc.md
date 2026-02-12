## Overview:
This file defines a `FileProcessor` class responsible for abstracting common file system operations, including recursively listing files based on a specific extension, safely reading file content, and saving generated documentation to a structured path with a language-specific suffix.

## Classes:
*   `FileProcessor`: Manages file system interactions such as locating, reading, and writing files, particularly for documentation generation purposes.

## Functions & Methods:
| Name | Parameters | Responsibility |
| :------------------------- | :------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `__init__`                 | `self`, `target_extension` | Initializes the `FileProcessor` instance, setting the file extension to be targeted for operations. |
| `list_files`               | `self`, `directory_path` | Recursively searches the specified directory for all files matching the `target_extension`, excluding any files within `.venv` directories. |
| `read_file_content`        | `self`, `file_path` | Reads and returns the entire content of the given file using UTF-8 encoding, handling potential errors during the read operation. |
| `save_documentation`       | `self`, `original_path`, `documentation`, `output_base_dir`, `lang_suffix` | Saves the provided `documentation` string to a new file within the `output_base_dir`. The output file is named based on the `original_path`'s stem, appended with the `lang_suffix` and `_doc.md`. It ensures the output directory exists. |