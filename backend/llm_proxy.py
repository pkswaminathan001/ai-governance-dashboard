import google.generativeai as genai
import os

# Configure API Key (Load from environment variables)
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

class GeminiProxy:
    def __init__(self, model_name="gemini-1.5-flash"):
        self.model = genai.GenerativeModel(model_name)
    
    def generate(self, prompt: str, system_instruction: str = "You are a helpful AI assistant."):
        # Governance Guardian Prompt: We inject safety instructions here
        full_prompt = f"{system_instruction}\n\nUser Query: {prompt}"
        
        try:
            response = self.model.generate_content(full_prompt)
            # Strictly return the text, or handle blocked responses
            if response.prompt_feedback.block_reason:
                return f"ERROR: Request blocked by Google Safety filters. Reason: {response.prompt_feedback.block_reason}"
            return response.text
        except Exception as e:
            return f"Error calling Gemini: {str(e)}"
