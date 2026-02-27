import utils

print("Name: Mirza Md. Shafi Uddin")
print("Today's Date: Fri 27 Feb")

try:
    result_1 = utils.add(10, 12)
    result_2 = utils.subtract(25, 5)
    result_3 = utils.multiply(15, 18)
    result_4 = utils.divide(20, 4)

    print("Addition:", result_1)
    print("Subtraction:", result_2)
    print("Multiplication:", result_3)
    print("Division:", result_4)
except (ValueError, TypeError) as e:
    print("Error:", e)