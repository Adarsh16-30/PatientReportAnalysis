import json
from langchain_core.language_models.base import BaseLanguageModel


class EducationCoachAgent:
    """
    Takes a diagnosis and gives the patient some simple, friendly advice
    and links.
    """

    def __init__(self, llm: BaseLanguageModel):
        """
        Standard setup, just pass in the LLM.
        """
        self.llm = llm

    def educate(self, scenario: dict) -> dict:
        """
        Generates easy-to-understand health tips.
        
        Args:
            scenario (dict): Expects stuff like diagnosis, risk, age...
        """
        
        # Another prompt that asks for a specific JSON structure.
        # Asking for links is a bit risky, but let's see how the LLM does.
        prompt = (
            f"Provide 5 simple health tips for a {scenario['age']}-year-old with {scenario['diagnosis']} "
            f"(risk: {scenario['risk_level']}), experiencing: {scenario['symptoms']}. "
            "Add a short title and up to 2 reputable web links. Format as valid JSON: "
            '{"title": "...", "advice_points": ["...", "..."], "links": ["..."]}'
        )
        try:
            # Fire away!
            response_text = self.llm.invoke(prompt)

            # Same as the other agent: get the actual string content
            data = response_text.content if hasattr(response_text, "content") else str(response_text)

            # Parse the JSON string
            result = json.loads(data)

            # Make sure we got the main keys
            assert all(key in result for key in ["title", "advice_points", "links"])
        except Exception as e:
            # Fallback if the JSON is bad or the LLM fails
            print(f"EducationCoachAgent LLM error: {e}")
            result = {
                "title": "Health Education",
                "advice_points": [f"Failed to generate advice: {str(e)}"],
                "links": []
            }
        return result
