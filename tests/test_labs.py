import itertools
import unittest
from platform_lab.gateway import decide, simulate
from platform_lab.local_ai import answer
from platform_lab.threat_model import EXAMPLE, REQUIRED, validate

class Labs(unittest.TestCase):
    def test_policy_matrix(self):
        for role, label, dest in itertools.product(['employee','reviewer','unknown'], ['public','internal','restricted','unknown'], ['local','cloud','unknown']):
            with self.subTest(role=role,label=label,dest=dest):
                expected = role in ('employee','reviewer') and label in ('public','internal','restricted') and dest in ('local','cloud') and (label != 'restricted' or role == 'reviewer') and (dest != 'cloud' or label == 'public')
                result = decide(role,label,dest)
                self.assertEqual(result.allowed, expected)
                self.assertEqual(result.route, dest if expected else None)
    def test_denied_has_no_response(self):
        self.assertIsNone(simulate('employee','restricted','local')['response'])
    def test_mock_response(self):
        self.assertEqual(simulate('employee','public','local')['response'], 'Synthetic model response')
    def test_local_known(self):
        self.assertIn('9 AM', answer('hours'))
    def test_local_unknown(self):
        self.assertEqual(answer('unknown'), 'No approved synthetic document found.')
    def test_threat_model(self):
        self.assertTrue(validate(EXAMPLE))
        for key in REQUIRED:
            with self.subTest(key=key):
                self.assertFalse(validate({k:v for k,v in EXAMPLE.items() if k != key}))
                self.assertFalse(validate({**EXAMPLE,key:' '}))
