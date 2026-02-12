## Overview:
This file defines a utility class, `CodeSplitter`, designed to break down long strings of code into smaller, manageable chunks. This is particularly useful for processing large codebases where individual files or sections might exceed a model's context window, allowing for sequential processing while maintaining context between parts.

## Classes:
*   `CodeSplitter`: Manages the logic for splitting code strings into smaller, potentially overlapping, pieces based on configurable chunk sizes.

## Functions & Methods:
| Name | Parameters | Responsibility |
| :---------------- | :----------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `__init__` | `self`, `chunk_size`, `chunk_overlap` | Initializes a `CodeSplitter` instance, setting the maximum character count for each `chunk_size` and the `chunk_overlap` to maintain context between generated chunks. |
| `split_code` | `self`, `code` | Takes a `code` string and splits it into a list of smaller strings (chunks). If the input `code` is shorter than or equal to `chunk_size`, it returns the `code` as a single-element list. Otherwise, it iteratively extracts chunks, ensuring subsequent chunks have a specified `chunk_overlap` to preserve context. |