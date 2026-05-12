import psycopg2
import random
import pandas as pd
from collections import Counter
from statistics import variance
import math

from config import settings

# Read colors from HTML file
df = pd.read_html("python_class_question.html")[0]
print(df)

# Extract all colors from the table
colors_raw = []
for day_colors in df['COLOURS']:
    # Split by comma and clean up
    day_list = [color.strip().upper() for color in str(day_colors).split(',')]
    colors_raw.extend(day_list)

# Remove any empty strings
colors = [c for c in colors_raw if c]

print(f"\nTotal colors extracted: {len(colors)}")
print(f"First 10 colors: {colors[:10]}")

# Count frequency of each color
color_freq = Counter(colors)
print(f"\nColor Frequencies: {dict(color_freq)}")

# 1. MEAN COLOR (categorical value)
print("1. MEAN COLOR")

# Convert colors to categorical values (1 to len(unique_colors))
unique_colors = sorted(set(colors))
color_to_category = {color: i+1 for i, color in enumerate(unique_colors)}
category_to_color = {i+1: color for i, color in enumerate(unique_colors)}

print(f"Color categories: {color_to_category}")

# Calculate mean: sum(category_value * frequency) / sum(frequency)
mean_category = sum(color_to_category[color] * freq for color, freq in color_freq.items()) / len(colors)
mean_color = category_to_color[round(mean_category)]

print(f"Mean category value: {mean_category:.2f}")
print(f"Mean color (closest): {mean_color}")

# 2. MOST WORN COLOR (Mode)
print("2. MOST WORN COLOR (MODE)")

most_worn = color_freq.most_common(1)[0]
print(f"Most worn color: {most_worn[0]} (worn {most_worn[1]} times)")

# 3. MEDIAN COLOR
print("3. MEDIAN COLOR")

# Sort colors by their category values
sorted_colors = sorted(colors, key=lambda x: color_to_category[x])
median_idx = len(sorted_colors) // 2
median_color = sorted_colors[median_idx]

print(f"Sorted colors by category: {sorted_colors}")
print(f"Median color: {median_color}")

# 4. BONUS: VARIANCE OF COLORS
print("4. BONUS: VARIANCE OF COLORS")

# Convert colors to category values
color_categories = [color_to_category[color] for color in colors]
color_variance = variance(color_categories)

print(f"Color categories: {color_categories}")
print(f"Variance of colors: {color_variance:.2f}")

# 5. BONUS: PROBABILITY OF RED
print("5. BONUS: PROBABILITY OF RED")

red_count = color_freq.get('RED', 0)
probability_red = red_count / len(colors)

print(f"Red count: {red_count}")
print(f"Total colors: {len(colors)}")
print(f"Probability of red: {probability_red:.4f} ({probability_red*100:.2f}%)")

# 6. SAVE COLORS AND FREQUENCIES TO POSTGRESQL
print("6. SAVE TO POSTGRESQL DATABASE")

try:
    # Connect to PostgreSQL using environment variables
    conn = psycopg2.connect(
        dbname=settings.DATABASE_NAME,
        user=settings.DATABASE_USERNAME,
        password=settings.DATABASE_PASSWORD,
        host=settings.DATABASE_HOSTNAME,
        port=settings.DATABASE_PORT,
    )
    cur = conn.cursor()
    
    # Create table if it doesn't exist
    create_table_query = """
    CREATE TABLE IF NOT EXISTS color_analysis (
        id SERIAL PRIMARY KEY,
        color VARCHAR(50),
        frequency INT
    );
    """
    cur.execute(create_table_query)
    
    # Clear previous data
    cur.execute("DELETE FROM color_analysis;")
    
    # Insert color frequencies
    for color, freq in color_freq.items():
        insert_query = """
        INSERT INTO color_analysis (color, frequency)
        VALUES (%s, %s);
        """
        cur.execute(insert_query, (
            color, 
            freq
        ))
    
    conn.commit()
    print("✓ Successfully saved colors and analysis to PostgreSQL database")
    print(f"  Table 'color_analysis' updated with {len(color_freq)} color entries")
    
    # Display saved data
    cur.execute("SELECT color, frequency FROM color_analysis ORDER BY color;")
    rows = cur.fetchall()
    print("\n  Saved data:")
    for row in rows:
        print(f"    - {row[0]}: {row[1]} times")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"✗ Database error: {e}")
    print("  Make sure PostgreSQL is running and credentials are correct")

# 7. BONUS: RECURSIVE SEARCHING ALGORITHM
print("7. BONUS: RECURSIVE SEARCH ALGORITHM")

def recursive_search(arr, target, index=0):
    """
    Recursively search for a target value in a list.
    Returns the index if found, else -1.
    """
    if index >= len(arr):
        return -1
    
    if arr[index] == target:
        return index
    
    return recursive_search(arr, target, index + 1)

# Test the recursive search
test_numbers = [5, 12, 3, 8, 19, 7, 15, 2, 9, 11]
print(f"Test array: {test_numbers}")

# Use default value (no interactive input)
search_num = 8
print(f"Searching for: {search_num}")

result_index = recursive_search(test_numbers, search_num)

if result_index != -1:
    print(f"✓ Number {search_num} found at index {result_index}")
else:
    print(f"✗ Number {search_num} not found in the array")

# ============================================================================
# 8. RANDOM 4-DIGIT BINARY TO BASE 10
# ============================================================================
print("\n--- 8. RANDOM 4-DIGIT BINARY TO BASE 10 ---")

# Generate random 4-digit binary number (0s and 1s)
random_binary = ''.join(str(random.randint(0, 1)) for _ in range(4))
decimal_value = int(random_binary, 2)

print(f"Random 4-digit binary: {random_binary}")
print(f"Converted to base 10: {decimal_value}")

# ============================================================================
# 9. SUM OF FIRST 50 FIBONACCI NUMBERS
# ============================================================================
print("\n--- 9. SUM OF FIRST 50 FIBONACCI NUMBERS ---")

def fibonacci_sequence(n):
    """Generate first n Fibonacci numbers."""
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib[:n]

fib_numbers = fibonacci_sequence(50)
fib_sum = sum(fib_numbers)

print(f"First 10 Fibonacci numbers: {fib_numbers[:10]}")
print(f"First 50 Fibonacci numbers: {fib_numbers}")
print(f"Sum of first 50 Fibonacci numbers: {fib_sum}")

print("\n" + "="*60)
print("ANALYSIS COMPLETE")
print("="*60)
