# Default values
a1 = [1, 5, 10, 20, 40, 80]
a2 = [6, 7, 20, 80, 100]
a3 = [3, 4, 15, 20, 30, 70, 80, 120]

# Convert the arrays to sets
a1={i for i in a1}
a2={i for i in a2}
a3={i for i in a3}

# Output the union of the three sets
print(a1&a2&a3)
