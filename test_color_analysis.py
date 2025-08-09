#!/usr/bin/env python3
"""
Test script for Color Analysis functionality
"""

from color_analysis import ColorAnalyzer
import unittest

class TestColorAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = ColorAnalyzer()
    
    def test_color_frequencies(self):
        """Test that color frequencies are calculated correctly"""
        self.assertIsInstance(self.analyzer.color_frequencies, dict)
        self.assertGreater(len(self.analyzer.color_frequencies), 0)
    
    def test_mean_color(self):
        """Test mean color calculation"""
        mean_color = self.analyzer.get_mean_color()
        self.assertIsInstance(mean_color, str)
        self.assertGreater(len(mean_color), 0)
    
    def test_most_worn_color(self):
        """Test most worn color calculation"""
        most_worn = self.analyzer.get_most_worn_color()
        self.assertIsInstance(most_worn, str)
        self.assertGreater(len(most_worn), 0)
    
    def test_median_color(self):
        """Test median color calculation"""
        median_color = self.analyzer.get_median_color()
        self.assertIsInstance(median_color, str)
        self.assertGreater(len(median_color), 0)
    
    def test_color_variance(self):
        """Test color variance calculation"""
        variance = self.analyzer.get_color_variance()
        self.assertIsInstance(variance, (int, float))
        self.assertGreaterEqual(variance, 0)
    
    def test_red_probability(self):
        """Test red probability calculation"""
        probability = self.analyzer.get_red_probability()
        self.assertIsInstance(probability, (int, float))
        self.assertGreaterEqual(probability, 0)
        self.assertLessEqual(probability, 1)
    
    def test_recursive_search(self):
        """Test recursive search functionality"""
        test_numbers = [1, 3, 5, 7, 9, 11, 13, 15]
        
        # Test existing number
        result = self.analyzer.recursive_search(test_numbers, 7)
        self.assertEqual(result, 3)
        
        # Test non-existing number
        result = self.analyzer.recursive_search(test_numbers, 10)
        self.assertEqual(result, -1)
    
    def test_binary_number_generation(self):
        """Test binary number generation"""
        binary_str, decimal_val = self.analyzer.generate_binary_number()
        
        self.assertIsInstance(binary_str, str)
        self.assertEqual(len(binary_str), 4)
        self.assertTrue(all(bit in '01' for bit in binary_str))
        
        self.assertIsInstance(decimal_val, int)
        self.assertGreaterEqual(decimal_val, 0)
        self.assertLessEqual(decimal_val, 15)
    
    def test_fibonacci_sum(self):
        """Test Fibonacci sum calculation"""
        fib_sum = self.analyzer.sum_fibonacci_50()
        self.assertIsInstance(fib_sum, int)
        self.assertGreater(fib_sum, 0)

def run_tests():
    """Run all tests"""
    print("Running tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)

if __name__ == "__main__":
    run_tests() 