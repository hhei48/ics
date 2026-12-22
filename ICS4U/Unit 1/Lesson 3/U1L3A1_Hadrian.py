# Coordinate table
coordinates = [(-88,65),(-86,80),(-86,-79),(-85,47),(-83,-33),(-82,58),(-79,16),(-79,-46),(-78,-86),(-77,-55),(-77,21),(-76,88),(-75,-80),(-75,27),(-75,-58),(-73,-76),(-72,-24),(-69,42),(-68,-12),(-67,-23),(-67,4),(-66,75),(-62,47),(-61,46),(-60,-48),(-59,-4),(-59,-66),(-57,-18),(-56,-17),(-56,11),(-55,84),(-53,4),(-52,-43),(-49,71),(-48,71),(-47,71),(-45,-73),(-43,-27),(-37,63),(-36,0),(-34,-4),(-32,-26),(-30,84),(-28,74),(-23,32),(-22,7),(-18,-30),(-17,24),(-15,-66),(-13,89),(-13,-9),(-10,17),(-9,55),(-8,58),(-7,-22),(-3,21),(-3,63),(-2,-6),(0,48),(0,-47),(4,1),(5,14),(5,-56),(9,-23),(11,-37),(15,-59),(16,-52),(16,67),(19,-1),(21,-52),(25,72),(26,27),(27,-20),(38,31),(39,58),(42,-68),(43,-2),(45,-46),(45,-71),(50,2),(53,-59),(53,75),(53,78),(60,90),(62,-37),(65,38),(70,51),(70,7),(73,-83),(76,-41),(80,74),(81,13),(83,-6),(84,-19),(85,-26),(86,21),(87,27),(87,55),(88,-36),(89,34)]
# Quadrant table
quadrant_table={
    (False, False): 3,
    (False, True): 2,
    (True, False): 4,
    (True, True): 1
}
# Empty array 0 for no quadrants
result=[[] for _ in range(5)]
# Loop through the coordinate table
for x, y in coordinates:
    # lookup quadrant in table using bool
    quadrant=quadrant_table[(x>0, y>0)]
    # Lies on the axis
    if x==0 or y==0:
        # Set to 0
        quadrant=0
    # add the quadrant
    result[quadrant].append((x, y))
# Loop through the quadrants
for quadrant in range(5):
    # Not quadrant
    if quadrant==0:
        # Change word
        word="not in any quadrant"
    # Valid quadrant
    else:
        # Change the word
        word=f"in quadrant {quadrant}"
    # Print the title
    print(f"The following coordinates are {word}: ", end="")
    # Prints all the coordinates in the quadrant
    for coordinate in result[quadrant]:
        # Print with spaces
        print(coordinate, end=" ")
    # Do double line for clarity
    print("\n")
    
