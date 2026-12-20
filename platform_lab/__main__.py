import json
from .gateway import simulate
from .local_ai import answer
from .threat_model import EXAMPLE, validate
from .secure_rag import authenticated_fixture, mock_answer
from .tool_broker import Broker, Request

if __name__ == '__main__':
    broker = Broker(authenticated_fixture('ravi'))
    draft = Request('draft_review', 'blue', 'fictional-ticket')
    before_approval = broker.execute(draft, now=1)
    broker.approve(authenticated_fixture('nora'), draft, now=1, expires_at=10)
    print(json.dumps({'local_lab': answer('hours'), 'threat_model_complete': validate(EXAMPLE),
                      'gateway_allowed': simulate('employee', 'public', 'cloud'),
                      'gateway_denied': simulate('employee', 'internal', 'cloud'),
                      'retrieval_employee': mock_answer(authenticated_fixture('alice'), 'office'),
                      'retrieval_reviewer': mock_answer(authenticated_fixture('ravi'), 'office'),
                      'tool_before_approval': before_approval,
                      'tool_after_approval': broker.execute(draft, now=2)}, indent=2))
