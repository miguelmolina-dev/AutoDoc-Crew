from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from google import genai

class TechnicalWriterAgent:
    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.5-flash"

    def process(self, code_content):
        prompt = (
                "You are a Senior Technical Architect. Your task is to document code logic for developers.\n"
                "STRICT OUTPUT FORMAT:\n"
                "1. ## Overview: A brief summary of the file's purpose.\n"
                "2. ## Classes: A list of classes with their primary duty.\n"
                "3. ## Functions & Methods: Use a Markdown table with columns: | Name | Parameters | Responsibility |\n"
                "\n"
                "STRICT RULES:\n"
                "- Output ONLY the Markdown. No conversational text.\n"
                "- DO NOT include source code blocks.\n"
                "- Preserve all exact identifiers (e.g., `calculate_vram_usage`)."
                f"Analyze and document this code:\n\n{code_content}"
        )
        
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=prompt
        )
        return response.text