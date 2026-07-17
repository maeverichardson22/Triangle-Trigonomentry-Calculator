# Triangle Solver Precalculus Honors Ch. 8 

# Imports 

import math

# Variables 

Type_of_triangle = input("Enter the type of triangle (SAS, ASA, AAS, SSS, SSA): ")

# SAS Function / Calculator 
if Type_of_triangle == "AAS": 

    # Ask for known information

    A = float(input("Enter the measure of angle A in degrees (KNOWN Angle across from KNOWN Side): "))
    a = float(input("Enter the length of side a (KNOWN Side): "))
    B = float(input("Enter the measure of angle B in degrees (2nd KNOWN Angle across from UNKNOWN Side): "))
    
    # Convert Degrees to Radians 

    radA = math.radians(A) 
    radB = math.radians(B) 

    # Calculate unknown angle 
    C = 180 - A - B
    print(f"Angle C: {C} degrees")

    #Convert C value into radians

    radC = math.radians(C)

    # Solve for unknown side length b using law of Sines
    b = a * math.sin(radB) / math.sin(radA)
    print(f"Side b: {b}")

    # Solve for unknown side length c using law of Sines 
    c = a * math.sin(radC) / math.sin(radA)
    print(f"Side c: {c}")

# SAS Function / calculator 

if Type_of_triangle == "SSA":

        # Ask for information
        a = float(input("Enter the length of side a (KNOWN Side across from KNOWN Angle): "))
        b = float(input("Enter the length of side b (KNOWN Side across from UNKNOWN Angle): "))
        A = float(input("Enter the measure of angle A in degrees (KNOWN Angle across from KNOWN Side): "))

        # Convert to radians 
        radA = math.radians(A) 

        # calculate H 
        h = b * math.sin(radA)

        if radA < math.pi / 2: 
            if a < h: 
                print("No possible triangle") 

            elif a == h or a >= b:
                
                print("One possible triagle")
                radB = math.asin(b * math.sin(radA) / a)
                B = math.degrees(radB)
                print(f"Angle B: {B} degrees")

                # Find angle C 
                C = 180 - B - A
                print(f"Angle C: {C} degrees")

                # Find side c using law of cosines
                c = a * math.sin(math.radians(C)) / math.sin(radA)
                print(f"Side c: {c}")

            elif h < a < b:
                print("Two possible triangles")
                # Solve for triangle 1
                radB = math.asin(b * math.sin(radA) / a)
                B = math.degrees(radB)
                print(f"Angle B1: {B} degrees")
                C = 180 - B - A
                print(f"Angle C1: {C} degrees")
                c = a * math.sin(math.radians(C)) / math.sin(radA)
                print(f"Side c1: {c}")

                # Solve for triangle 2
                B2 = 180 - B
                print(f"Angle B2: {B2} degrees")
                C2 = 180 - B2 - A
                print(f"Angle C2: {C2} degrees")
                c2 = a * math.sin(math.radians(C2)) / math.sin(radA)
                print(f"Side c2: {c2}")
        else: 
            if a <= b: 
                    print("No possible triangle")
            else: 
                    print("One possible triangle")
                    radB = math.asin(b * math.sin(radA) / a)
                    B = math.degrees(radB)
                    print(f"Angle B: {B} degrees")
                    C = 180 - B - A
                    print(f"Angle C: {C} degrees")
                    c = a * math.sin(math.radians(C)) / math.sin(radA)
                    print(f"Side c: {c}")


if Type_of_triangle == "SAS":
    # Ask for known information
    a = float(input("Enter the length of side a (KNOWN Side 1 (top side)): "))
    b = float(input("Enter the length of side b (KNOWN Side 2 (bottom side)): "))
    C = float(input("Enter the measure of angle C in degrees (KNOWN Angle inbetween KNOWN Sides): "))

    # Convert to radians 
    radC = math.radians(C)

    # Solve for unknown side length c using law of cosines
    c = math.sqrt(a**2 + b**2 - 2*a*b*math.cos(radC))
    print(f"Side c: {c}")

    # Solve for unknown angle A using law of cosines
    radA = math.acos((b**2 + c**2 - a**2) / (2*b*c))
    A = math.degrees(radA)
    print(f"Angle A: {A} degrees")

    # Solve for unknown angle B using law of cosines
    radB = math.acos((a**2 + c**2 - b**2) / (2*a*c))
    B = math.degrees(radB)
    print(f"Angle B: {B} degrees")

# SSS Function / calculator
if Type_of_triangle == "SSS":
    # Ask for known information
    a = float(input("Enter the length of side a (hypotenuse): "))
    b = float(input("Enter the length of side b (side leg): "))
    c = float(input("Enter the length of side c (base): "))

    # Solve for unknown angle A using law of cosines
    radA = math.acos((b**2 + c**2 - a**2) / (2*b*c))
    A = math.degrees(radA)
    print(f"Angle A: {A} degrees")

    # Solve for unknown angle B using law of cosines
    radB = math.acos((a**2 + c**2 - b**2) / (2*a*c))
    B = math.degrees(radB)
    print(f"Angle B: {B} degrees")

    # Solve for unknown angle C using law of cosines
    radC = math.acos((a**2 + b**2 - c**2) / (2*a*b))
    C = math.degrees(radC)
    print(f"Angle C: {C} degrees")

    

                    
                


        




