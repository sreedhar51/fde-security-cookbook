"""Check completeness of a small, synthetic threat-model record."""
REQUIRED = {'asset', 'boundary', 'risk', 'control', 'owner', 'verification'}

def validate(record: dict) -> bool:
    return all(isinstance(record.get(k), str) and bool(record[k].strip()) for k in REQUIRED)

EXAMPLE = {'asset': 'synthetic documents', 'boundary': 'application to model adapter',
           'risk': 'unapproved data routing', 'control': 'deny non-public cloud routing',
           'owner': 'fictional application team', 'verification': 'gateway policy matrix tests'}
