# test_envoyenchilada.py
"""
Tests for EnvoyEnchilada module.
"""

import unittest
from envoyenchilada import EnvoyEnchilada

class TestEnvoyEnchilada(unittest.TestCase):
    """Test cases for EnvoyEnchilada class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = EnvoyEnchilada()
        self.assertIsInstance(instance, EnvoyEnchilada)
        
    def test_run_method(self):
        """Test the run method."""
        instance = EnvoyEnchilada()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
