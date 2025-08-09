# Python Basic Developer Test - Color Analysis

This program analyzes dress colors worn by Bincom staff throughout the week and answers various questions about the color distribution.

## Features

1. **Mean Color Analysis** - Finds the most frequently worn color
2. **Most Worn Color** - Identifies the color worn most throughout the week
3. **Median Color** - Finds the median color by frequency
4. **Color Variance** - Calculates variance of color frequencies
5. **Red Probability** - Calculates probability of randomly selecting red
6. **PostgreSQL Integration** - Saves color frequencies to database
7. **Recursive Search** - Implements recursive search algorithm
8. **Binary Number Generator** - Generates random 4-digit binary numbers
9. **Fibonacci Sum** - Sums the first 50 Fibonacci numbers

## Requirements

- Python 3.x
- psycopg2-binary (for PostgreSQL integration)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. For PostgreSQL integration, you'll need:
   - PostgreSQL server running
   - Database named 'color_analysis'
   - User 'postgres' with password 'password' (or modify the connection parameters)

## Usage

Run the main program:
```bash
python color_analysis.py
```

## Data Source

The program analyzes color data from the provided HTML table showing dress colors worn by Bincom staff:

- **Monday**: GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN
- **Tuesday**: ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE
- **Wednesday**: GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE
- **Thursday**: BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN
- **Friday**: GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE

## Output

The program will display:
- Color frequencies for all colors worn
- Answers to all the analysis questions
- Results of the recursive search test
- Generated binary number and its decimal equivalent
- Sum of the first 50 Fibonacci numbers

## Notes

- The PostgreSQL integration is commented out by default to avoid connection errors
- The program includes error handling for database connections
- All bonus questions are implemented
- The recursive search algorithm is tested with sample data 