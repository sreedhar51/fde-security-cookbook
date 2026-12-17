import json
from .gateway import simulate
from .local_ai import answer
from .threat_model import EXAMPLE, validate

if __name__ == '__main__':
    print(json.dumps({'local_lab': answer('hours'), 'threat_model_complete': validate(EXAMPLE),
                      'gateway_allowed': simulate('employee', 'public', 'cloud'),
                      'gateway_denied': simulate('employee', 'internal', 'cloud')}, indent=2))
