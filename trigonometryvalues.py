import math

def trig_values(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    
    sine = math.sin(angle_radians)
    cosine = math.cos(angle_radians)
    tangent = math.tan(angle_radians)
    
    print(f"Angle: {angle_degrees}°")
    print(f"sin({angle_degrees}) = {sine}")
    print(f"cos({angle_degrees}) = {cosine}")
    print(f"tan({angle_degrees}) = {tangent}")

angle = float(input("Enter angle in degrees: "))
trig_values(angle)
