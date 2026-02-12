## Overview:
This file defines an agent responsible for orchestrating the generation of a comprehensive `PROJECT_README.md` by leveraging a generative AI model. It synthesizes project structure details and individual module summaries into a single, cohesive documentation entry point.

## Classes:
*   `MasterArchitectAgent`: Manages the connection to a generative AI client and orchestrates the creation of a master project README by providing structured prompts to an AI model.

## Functions & Methods:
| Name | Parameters | Responsibility |
|---|---|---|
| `__init__` | `self`, `api_key` | Initializes the `MasterArchitectAgent` by setting up the generative AI client with the provided `api_key` and defining the specific AI model (`gemini-2.5-flash`) to be used for content generation. |
| `create_master_readme` | `self`, `all_markdown_summaries`, `project_tree` | Constructs a detailed prompt for the generative AI model, incorporating the overall `project_tree` and individual `all_markdown_summaries`. It then sends this prompt to the configured AI model to generate and return the content for the `PROJECT_README.md`. |