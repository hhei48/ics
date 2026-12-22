# The list in the question
a=[679, 547, 549, 325, 217, 820, 276, 193, 12, 592, 172, 838, 939, 19, 616, 944, 765, 389, 458, 924, 864, 108, 800, 287, 60, 555, 613, 564, 193, 601, 744, 274, 193, 455, 918, 583, 762, 581, 748, 367, 285, 18, 587, 139, 408, 962, 91, 964, 417, 949, 300, 518, 52, 534, 944, 18, 620, 886, 500, 885, 67, 570, 925, 40, 727, 362, 931, 22, 402, 980, 770, 366, 401, 542, 684, 465, 101, 659, 295, 716, 652, 526, 738, 342, 853, 476, 165, 867, 241, 423, 457, 990, 153, 540, 510, 322, 723, 909, 297, 112]
# The length of the array
n=len(a)

# Iterate through the entire array
for i in range(n):
    # Pointer 2 for iterating past i
    for j in range(i, n):
        # If the first pointer is bigger than the second, then swap it
        if a[i]>a[j]:
            # Swap
            a[i], a[j]=a[j], a[i]

# Print the array
print(a)
