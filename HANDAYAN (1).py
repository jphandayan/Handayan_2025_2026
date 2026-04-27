g= 9.8
angle = int(input("Enter launch angle (degrees):"))
distance= int(input("Enter the maximum distance (meters):"))
import math
radians= math.radians(angle)
launch= math.sqrt(distance*g/math.sin(2*radians))
final= launch//1
print ("Required launch speed:",final)
