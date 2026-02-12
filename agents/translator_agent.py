from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from google import genai

class LocalizationAgent:
    def __init__(self, api_key):
        # The client uses the API key directly
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.5-flash"

    def process(self, english_markdown):
        prompt = (
                "You are a Technical Translator specializing in Software Documentation. "
                "Translate the provided Markdown from English to Spanish.\n"
                "CRITICAL:\n"
                "- Identifiers inside backticks (e.g. `get_user_data`) MUST NOT be translated.\n"
                "- Keep the table structure intact."
                f"Translate this documentation:\n\n{english_markdown}"
            )
    
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=prompt
        )
        return response.text