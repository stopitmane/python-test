#!/usr/bin/env python3
"""
Python Basic Developer Test - Color Analysis
Analyzes dress colors worn by Bincom staff throughout the week
"""

import re
import random
import statistics
from collections import Counter
import psycopg2
from psycopg2 import sql
import json

class ColorAnalyzer:
    def __init__(self):
        # Color data from the web page
        self.color_data = {
            'MONDAY': 'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN',
            'TUESDAY': 'ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE',
            'WEDNESDAY': 'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE',
            'THURSDAY': 'BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN',
            'FRIDAY': 'GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE'
        }
        
        # Parse colors
        self.all_colors = []
        for day, colors_str in self.color_data.items():
            colors = [color.strip() for color in colors_str.split(',')]
            self.all_colors.extend(colors)
        
        # Create color frequency dictionary
        self.color_frequencies = Counter(self.all_colors)
        self.total_colors = len(self.all_colors)
    
    def get_mean_color(self):
        """1. Which color of shirt is the mean color?"""
        # For colors, we'll use the most frequent color as the "mean"
        # since calculating arithmetic mean for categorical data doesn't make sense
        return self.color_frequencies.most_common(1)[0][0]
    
    def get_most_worn_color(self):
        """2. Which color is mostly worn throughout the week?"""
        return self.color_frequencies.most_common(1)[0][0]
    
    def get_median_color(self):
        """3. Which color is the median?"""
        # For categorical data, we'll find the color that appears in the middle
        # when sorted by frequency
        sorted_colors = sorted(self.color_frequencies.items(), key=lambda x: x[1], reverse=True)
        median_index = len(sorted_colors) // 2
        return sorted_colors[median_index][0]
    
    def get_color_variance(self):
        """4. BONUS Get the variance of the colors"""
        frequencies = list(self.color_frequencies.values())
        return statistics.variance(frequencies)
    
    def get_red_probability(self):
        """5. BONUS if a colour is chosen at random, what is the probability that the color is red?"""
        red_count = self.color_frequencies.get('RED', 0)
        return red_count / self.total_colors if self.total_colors > 0 else 0
    
    def save_to_postgresql(self, host='localhost', database='color_analysis', user='postgres', password='password'):
        """6. Save the colours and their frequencies in postgresql database"""
        try:
            # Connect to PostgreSQL
            conn = psycopg2.connect(
                host=host,
                database=database,
                user=user,
                password=password
            )
            cursor = conn.cursor()
            
            # Create table if it doesn't exist
            create_table_query = """
            CREATE TABLE IF NOT EXISTS color_frequencies (
                id SERIAL PRIMARY KEY,
                color VARCHAR(50) NOT NULL,
                frequency INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
            cursor.execute(create_table_query)
            
            # Clear existing data
            cursor.execute("DELETE FROM color_frequencies")
            
            # Insert color frequencies
            for color, frequency in self.color_frequencies.items():
                insert_query = "INSERT INTO color_frequencies (color, frequency) VALUES (%s, %s)"
                cursor.execute(insert_query, (color, frequency))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving to PostgreSQL: {e}")
            return False
    
    def recursive_search(self, numbers, target, index=0):
        """7. BONUS write a recursive searching algorithm to search for a number entered by user in a list of numbers."""
        if index >= len(numbers):
            return -1
        if numbers[index] == target:
            return index
        return self.recursive_search(numbers, target, index + 1)
    
    def generate_binary_number(self):
        """8. Write a program that generates random 4 digits number of 0s and 1s and convert the generated number to base 10."""
        binary_digits = [random.choice([0, 1]) for _ in range(4)]
        binary_string = ''.join(map(str, binary_digits))
        decimal_value = int(binary_string, 2)
        return binary_string, decimal_value
    
    def sum_fibonacci_50(self):
        """9. Write a program to sum the first 50 fibonacci sequence."""
        def fibonacci(n):
            if n <= 1:
                return n
            return fibonacci(n-1) + fibonacci(n-2)
        
        # For efficiency, use iterative approach for larger numbers
        def fibonacci_iterative(n):
            if n <= 1:
                return n
            a, b = 0, 1
            for _ in range(2, n + 1):
                a, b = b, a + b
            return b
        
        fibonacci_sum = sum(fibonacci_iterative(i) for i in range(50))
        return fibonacci_sum

def main():
    print("=== Python Basic Developer Test - Color Analysis ===")
    print()
    
    # Initialize analyzer
    analyzer = ColorAnalyzer()
    
    # Display color frequencies
    print("Color Frequencies:")
    for color, freq in analyzer.color_frequencies.most_common():
        print(f"  {color}: {freq}")
    print()
    
    # Answer questions
    print("ANSWERS:")
    print("1. Mean color (most frequent):", analyzer.get_mean_color())
    print("2. Most worn color:", analyzer.get_most_worn_color())
    print("3. Median color:", analyzer.get_median_color())
    print("4. Variance of colors:", analyzer.get_color_variance())
    print("5. Probability of red:", f"{analyzer.get_red_probability():.4f}")
    print()
    
    # Test recursive search
    print("7. Recursive Search Test:")
    test_numbers = [1, 3, 5, 7, 9, 11, 13, 15]
    search_target = 7
    result = analyzer.recursive_search(test_numbers, search_target)
    print(f"   Searching for {search_target} in {test_numbers}")
    print(f"   Result: Found at index {result}" if result != -1 else f"   Result: Not found")
    print()
    
    # Generate binary number
    print("8. Random Binary Number:")
    binary_str, decimal_val = analyzer.generate_binary_number()
    print(f"   Generated binary: {binary_str}")
    print(f"   Decimal equivalent: {decimal_val}")
    print()
    
    # Sum first 50 Fibonacci numbers
    print("9. Sum of first 50 Fibonacci numbers:")
    fib_sum = analyzer.sum_fibonacci_50()
    print(f"   Sum: {fib_sum}")
    print()
    
    # Save to PostgreSQL (commented out by default)
    print("6. PostgreSQL Database:")
    print("   Note: PostgreSQL connection requires setup. Uncomment the line below to save data.")
    # success = analyzer.save_to_postgresql()
    # print(f"   Data saved successfully: {success}")

if __name__ == "__main__":
    main() 