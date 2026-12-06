import unittest
from app.privacy import mask_pii

class TestPrivacy(unittest.TestCase):
    def test_mask_email(self):
        self.assertEqual(mask_pii("Contact me at test@test.com"), "Contact me at [EMAIL]")
    def test_mask_phone(self):
        self.assertEqual(mask_pii("Call +1234567890"), "Call [PHONE]")

if 'name' == 'main':
    unittest.main()