import unittest
import os
from app.audit_logger import log_event

class TestAuditLogging(unittest.TestCase):
    def test_log_created(self):
        log_event("TEST_EVENT", "Testing audit log")
        self.assertTrue(os.path.exists('ai_audit.log'))

if 'name' == 'main':
    unittest.main()