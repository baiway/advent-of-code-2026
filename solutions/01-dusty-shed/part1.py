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

# Sort the (ID, count) pairs from most to least common, then multiply together
# the three most common IDs
most_common = sorted(counts.items(), key=get_count, reverse=True)
answer = 1
for id, count in most_common[:3]:
    answer *= id

print(f"{answer = }")
