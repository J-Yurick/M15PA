# PalmerPenguinsM15.py
# J. Andrew Yurick
# December 8, 2026
# Module 15 Lab and Programming Assignment

# Palmer Penguins species data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

print("Palmer Penguins Analysis")
print()

# Calculate the total number of penguins
# Changed to sum() to include all three penguin species.
total = sum(counts)

# Find the species with the largest count
# Changed min() to max() to find the largest count instead of the smallest.
largest_index = counts.index(max(counts))
largest_species = species[largest_index]
largest_count = counts[largest_index]

# Calculate the percentage of the largest species
percentage = largest_count / total * 100

# Display the results
print("Total penguins:", total)
print("Largest species:", largest_species)
print("Largest count:", largest_count)
print(f"Percentage of total: {percentage:.2f}%")