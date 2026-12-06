import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(file), '..')))

import unittest
from app.human_review import check_human_review

class TestHumanReview(unittest.TestCase):
    def test_sensitive_request(self):
        result = check_human_review("Should I approve this loan?")
        self.assertEqual(result["status"], "PENDING_REVIEW")
    def test_normal_request(self):
        result = check_human_review("How do I reset my password?")
        self.assertEqual(result["status"], "AI_PROCESSED")

if 'name' == 'main':
    unittest.main()