import numpy as np
# Note: This agent doesn't need langchain unless self.llm is used.

class RiskPredictorAgent:
    """
    This is a hybrid agent.
    It does some simple, fast math (rule-based) for a baseline risk score.
    THEN, if an LLM is provided, it uses that for a "smarter" second opinion
    and blends the two.
    """

    def __init__(self, llm=None):
        """
        Initialize. The LLM is optional!
        If no llm is given, it just runs the simple rule-based logic.
        """
        self.llm = llm

    def predict(self, demographics: dict, vitals: dict, lifestyle: dict) -> dict:
        """
        Calculates health risk.
        """

        # ----- 1. Rule-based risk calculation -----
        # Super simple, just add points for known risk factors.
        factors = []
        risk = 0.0

        # Check age
        age = demographics.get("age", 0)
        if age > 55:
            factors.append("Age > 55")
            risk += 2.0

        # Check sex
        sex = demographics.get("sex", "M").upper()
        if sex == "M" and age > 45:
            factors.append("Male over 45")
            risk += 1.0
        
        # Check BP
        bpsys = vitals.get("bpsys", 0)
        bpdia = vitals.get("bpdia", 0)
        if (120 <= bpsys <= 140) or (80 <= bpdia <= 90):
            factors.append("High blood pressure")
            risk += 2.0

        # Check heart rate
        hr = vitals.get("hr", 0)
        if 70 <= hr <= 90:
            factors.append("Elevated heart rate")
            risk += 1.0

        # Check lifestyle
        if lifestyle.get("smoker", False):
            factors.append("Smoker")
            risk += 3.0

        activity = lifestyle.get("activity", "sedentary").lower()
        if activity == "sedentary":
            factors.append("Sedentary lifestyle")
            risk += 1.0

        diet = lifestyle.get("diet", "average").lower()
        if diet in ["poor", "unhealthy"]:
            factors.append("Poor diet")
            risk += 1.0

        # 'clip' just makes sure the score stays between 0 and 10.
        risk_score = float(np.clip(risk, 0, 10))

        # Turn the number score into a simple category
        if risk_score >= 7:
            risk_level = "High"
        elif risk_score >= 4:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        # This is our baseline explanation
        explanation = (
            f"Rule-based factors: {', '.join(factors) if factors else 'None'}. "
            f"Score: {risk_score}/10, level: {risk_level}. "
        )

        # ----- 2. LLM-enhanced prediction (if we have an LLM) -----
        if self.llm:
            prompt = self.build_prompt(demographics, vitals, lifestyle)

            # Using .run() here, assuming it's a simpler LLM interface
            # (This might differ from .invoke() in the other agents)
            llm_response = self.llm.run(prompt)
            llm_data = self.parse_response(llm_response)

            # Blend the two scores. This is a very simple average.
            # We could get fancier (e.g., 70% rules, 30% LLM)
            risk_score = (risk_score + llm_data.get("risk_score", 0)) / 2
            # Let the LLM override the risk level if it found one
            risk_level = llm_data.get("risk_level", risk_level)
            # Add the LLM's reasoning to our explanation
            explanation += f"LLM Explanation: {llm_data.get('explanation', '')}"

        # Final output
        return {
            "risk_score": round(risk_score, 2),
            "risk_level": risk_level,
            "factors": factors, # The original *rule* factors
            "explanation": explanation.strip()
        }

    def build_prompt(self, demographics, vitals, lifestyle):
        """
        Just packs all the data into a text prompt for the LLM.
        """
        prompt = f"""
        Patient info:
        Age: {demographics.get('age')}, Sex: {demographics.get('sex')}
        Vitals:
        - BP: {vitals.get('bpsys')}/{vitals.get('bpdia')}, Heart Rate: {vitals.get('hr')}
        Lifestyle:
        - Smoker: {lifestyle.get('smoker')}, Activity: {lifestyle.get('activity')}, Diet: {lifestyle.get('diet')}
        
        Assess the overall health risk level - return risk score (0-10), risk category (Low, Medium, High), and explain your reasoning briefly.
        """
        return prompt

    def parse_response(self, response_text):
        """
        This is a *very* simple parser.
        It just looks for lines containing "risk level:" or "risk score:".
        This will break easily if the LLM changes its output format.
        
        A better way: ask the LLM for JSON (like in the other agents).
        """
        risk_level = None
        risk_score = None
        explanation = ""

        lines = response_text.strip().split("\n")
        for line in lines:
            line_lower = line.lower()
            if "risk level:" in line_lower:
                # Grab the text after the colon and clean it up
                risk_level = line.split(":")[-1].strip().capitalize()
            elif "risk score:" in line_lower:
                try:
                    # Try to convert the text after the colon to a number
                    risk_score = float(line.split(":")[-1].strip())
                except ValueError:
                    risk_score = None
            else:
                # Anything else is part of the explanation
                explanation += line + " "
        # Return what we found, with safe defaults
        return {
            "risk_level": risk_level or "Unknown",
            "risk_score": risk_score or 0,
            "explanation": explanation.strip()
        }
