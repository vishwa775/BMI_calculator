import sys
if len(sys.argv) != 3:
    print("Usage: python bmi_calculator.py <weight_in_kg> <height_in_m>")
    sys.exit()

weight = float(sys.argv[1])
height = float(sys.argv[2])

bmi = weight / (height * height)


print("BMI:", bmi)
