import json
from langchain_core.language_models.base import BaseLanguageModel


class SymptomAnalyzerAgent:
    """
    This agent's job is to take raw symptoms and try to make sense of them
    using an LLM.
    """

    def __init__(self, llm: BaseLanguageModel):
        """
        Just needs an LLM to work.
        """
        self.llm = llm

    def analyze(self, symptom_description: str, age: int, additional_info: dict = None) -> dict:

        # We build a specific prompt asking for JSON output.
        # This is way more reliable than just parsing plain text.
        prompt = (
            f"A patient aged {age} reports symptoms: '{symptom_description}'. "
            f"Additional info: {additional_info if additional_info else 'N/A'}.\n"
            "Provide clear, actionable advice, an urgency rating (Low/Medium/High), "
            "and your reasoning in simple terms. Format your response as valid JSON with keys: "
            '{"advice": "...", "priority": "...", "explanation": "..."}'
        )
        try:
            # Call the LLM
            response_text = self.llm.invoke(prompt)

            # LLM responses can be weird. Sometimes it's a string, sometimes an object.
            # This line tries to get the actual text content safely.
            data = response_text.content if hasattr(response_text, "content") else str(response_text)
            # Turn the LLM's string response into a real Python dict
            result = json.loads(data)
            # Quick check to make sure we got the keys we asked for.
            assert all(key in result for key in ["advice", "priority", "explanation"])
        except Exception as e:
            # If the LLM output is bad JSON or something else breaks,
            # we send back a standard error message.
            print(f"SymptomAnalyzerAgent LLM error: {e}")
            result = {
                "advice": "An error occurred while generating advice.",
                "priority": "Unknown",
                "explanation": f"Could not parse response: {str(e)}"
            }
        return result
