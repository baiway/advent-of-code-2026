import sys

def get_count(item):
    """Returns the count from an (ID, count) tuple"""
    return item[1]

# Get filename from command line
if len(sys.argv) != 2:
    sys.exit("Usage: python script.py <filename>")
filename = sys.argv[1]

# Read the IDs from the puzzle input
with open(filename, encoding="utf-8") as file:
    ids = [int(value) for value in file.read().split()]

# Count how many times each ID appears
counts = {}
for id in ids:
    counts[id] = counts.get(id, 0) + 1

# Sort the (ID, count) pairs from least to most common, then multiply together
# the three most common IDs
least_common = sorted(counts.items(), key=get_count)
answer = 1
for id, count in least_common[:3]:
    answer *= id

print(f"{answer = }")
