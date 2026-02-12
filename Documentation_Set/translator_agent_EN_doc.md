## Overview:
This file defines the `LocalizationAgent` class, which is responsible for translating technical documentation written in Markdown from English to Spanish. It leverages the Google Generative AI service, specifically the `gemini-2.5-flash` model, to perform the translation while adhering to specific rules such as preserving identifiers within backticks and maintaining table structures.

## Classes:
*   `LocalizationAgent`: Manages the interaction with the Google Generative AI service to translate English Markdown content into Spanish.

## Functions & Methods:
| Name | Parameters | Responsibility |
| :------------------------- | :--------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `__init__` | `api_key` (str) | Initializes the `LocalizationAgent` by creating a `genai.Client` instance with the provided API key and setting the specific `model_id` for translation, which is `gemini-2.5-flash`. |
| `process` | `english_markdown` (str) | Constructs a detailed prompt for the AI model, instructing it to act as a technical translator, translate the given `english_markdown` to Spanish, and critically preserve identifiers within backticks and table structures. It then sends this prompt to the configured Google Generative AI model and returns the translated text. |