# Placeholder — LangGraph Node: reputation_check
# TODO (Kritik): Query MongoDB ScamNumber collection for the normalised number
#   - Return: flag_count, confidence_score (historical), last_seen, linked_numbers[]
#   - If number not found: return { flag_count: 0, confidence_score: 0.0 }
#   Input:  { normalised_number: str }
#   Output: { reputation: { flag_count: int, confidence: float, linked_numbers: list } }
