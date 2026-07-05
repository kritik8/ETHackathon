# Placeholder — LangGraph Node: verdict_synthesize
# TODO (Kritik): LLM (Gemini 1.5 Pro) synthesises all upstream signals into a verdict
#   - Inputs: reputation, classification, retrieved_cases
#   - Prompt: structured CoT prompt asking LLM to weigh evidence and return JSON verdict
#   - Output: { verdict: "scam"|"legitimate"|"uncertain", confidence: float,
#               reasoning: str, evidence_summary: str }
