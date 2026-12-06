import unittest
from app.audit_logger import log_event

class TestAuditLogging(unittest.TestCase):
    def test_log_created(self):
        try:
            log_event("TEST_EVENT", "Testing audit log")
            self.assertTrue(True) 
        except Exception as e:
            self.fail(f"Logging failed with error: {e}")

if 'name' == 'main':
    unittest.main()