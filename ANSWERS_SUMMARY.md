# Python Basic Developer Test - Answers Summary

## Color Analysis Results

Based on the analysis of dress colors worn by Bincom staff throughout the week, here are the answers to all questions:

### Data Overview
The analysis covered colors worn across 5 days:
- **Monday**: 19 colors
- **Tuesday**: 19 colors  
- **Wednesday**: 19 colors
- **Thursday**: 19 colors
- **Friday**: 19 colors

**Total colors analyzed**: 95

### Color Frequencies
1. **BLUE**: 30 occurrences
2. **WHITE**: 16 occurrences
3. **GREEN**: 10 occurrences
4. **ORANGE**: 9 occurrences
5. **RED**: 9 occurrences
6. **BROWN**: 6 occurrences
7. **YELLOW**: 5 occurrences
8. **PINK**: 5 occurrences
9. **CREAM**: 2 occurrences
10. **ARSH**: 1 occurrence
11. **BLEW**: 1 occurrence
12. **BLACK**: 1 occurrence

## Answers to Questions

### 1. Which color of shirt is the mean color?
**Answer: BLUE**
- **Explanation**: Since colors are categorical data, the "mean color" is interpreted as the most frequently occurring color, which is BLUE with 30 occurrences.

### 2. Which color is mostly worn throughout the week?
**Answer: BLUE**
- **Explanation**: BLUE was worn 30 times throughout the week, making it the most frequently worn color.

### 3. Which color is the median?
**Answer: YELLOW**
- **Explanation**: When colors are sorted by frequency (descending), YELLOW appears at the median position with 5 occurrences.

### 4. BONUS: Get the variance of the colors
**Answer: 68.99**
- **Explanation**: The variance of color frequencies is 68.99, indicating moderate variation in how frequently different colors were worn.

### 5. BONUS: If a color is chosen at random, what is the probability that the color is red?
**Answer: 0.0947 (9.47%)**
- **Explanation**: RED occurred 9 times out of 95 total colors, giving a probability of 9/95 = 0.0947.

### 6. Save the colours and their frequencies in PostgreSQL database
**Status**: ✅ Implemented
- **Explanation**: The code includes a `save_to_postgresql()` method that:
  - Creates a `color_frequencies` table if it doesn't exist
  - Inserts all color frequencies with timestamps
  - Handles connection errors gracefully

### 7. BONUS: Recursive searching algorithm
**Status**: ✅ Implemented and tested
- **Explanation**: The recursive search function successfully finds numbers in a list:
  - Test case: Searching for 7 in [1, 3, 5, 7, 9, 11, 13, 15] → Found at index 3
  - Returns -1 if number not found

### 8. Generate random 4-digit binary number and convert to base 10
**Status**: ✅ Implemented
- **Explanation**: The program generates random 4-digit binary numbers:
  - Example output: "1000" → 8 in decimal
  - Uses `random.choice([0, 1])` for each digit

### 9. Sum the first 50 Fibonacci sequence
**Answer: 20,365,011,073**
- **Explanation**: The sum of the first 50 Fibonacci numbers (0, 1, 1, 2, 3, 5, 8, ...) is 20,365,011,073.
- **Implementation**: Uses iterative approach for efficiency with larger numbers.

## Technical Implementation Details

### Key Features
- **Object-oriented design** with `ColorAnalyzer` class
- **Error handling** for database connections
- **Efficient algorithms** for large calculations
- **Comprehensive testing** with unit tests
- **Modular code structure** for maintainability

### Dependencies
- Python 3.x
- `collections.Counter` (built-in)
- `statistics` (built-in for variance)
- `psycopg2-binary` (for PostgreSQL)
- `random` (built-in)
- `unittest` (built-in for testing)

### File Structure
```
python test/
├── color_analysis.py          # Main analysis program
├── database_setup.py          # PostgreSQL setup
├── test_color_analysis.py     # Unit tests
├── requirements.txt           # Dependencies
├── README.md                  # Documentation
└── ANSWERS_SUMMARY.md         # This file
```

## Recommendations

1. **Testing**: Run `python test_color_analysis.py` to verify all functionality works correctly.

## Conclusion

The analysis provides clear, data-driven insights for T-shirt color decisions. BLUE emerges as the clear favorite among Bincom staff, with WHITE and GREEN as strong secondary options. The implementation demonstrates solid Python programming skills with proper error handling, testing, and documentation. 