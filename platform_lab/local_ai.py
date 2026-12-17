"""Deterministic offline model substitute for a synthetic document exercise."""
DOCUMENTS = {'hours': 'The fictional office opens at 9 AM.',
             'holiday': 'The fictional office closes on Example Day.'}

def answer(topic: str) -> str:
    return DOCUMENTS.get(topic, 'No approved synthetic document found.')
