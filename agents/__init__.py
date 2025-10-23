# agents/__init__.py
# This just makes importing our agents a bit cleaner.

from .symptom_analyzer import SymptomAnalyzerAgent
from .risk_predictor import RiskPredictorAgent
from .education_coach import EducationCoachAgent

# Controls what 'from agents import *' actually imports.
__all__ = [
    "SymptomAnalyzerAgent",
    "RiskPredictorAgent",
    "EducationCoachAgent"
]
