# test_copperbeacon.py
"""
Tests for CopperBeacon module.
"""

import unittest
from copperbeacon import CopperBeacon

class TestCopperBeacon(unittest.TestCase):
    """Test cases for CopperBeacon class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CopperBeacon()
        self.assertIsInstance(instance, CopperBeacon)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CopperBeacon()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
