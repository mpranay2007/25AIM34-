# Computer Architecture - 25AIM34
# Question 2: Logical Shift Operations
# 8-bit Binary Numbers

BITS = 8
MASK = (1 << BITS) - 1


# Function for Logical Left Shift
def logical_left_shift(binary_number, positions):

    number = int(binary_number, 2)

    print("\nOriginal 8-bit number:", binary_number)

    for i in range(positions):

        number = (number << 1) & MASK

        print("After left shift", i + 1, ":",
              format(number, '08b'))

    print("Final Left Shift Result:",
          format(number, '08b'))


# Function for Logical Right Shift
def logical_right_shift(binary_number, positions):

    number = int(binary_number, 2)

    print("\nOriginal 8-bit number:", binary_number)

    for i in range(positions):

        number = number >> 1

        print("After right shift", i + 1, ":",
              format(number, '08b'))

    print("Final Right Shift Result:",
          format(number, '08b'))


# Question 2(a)
# Given number has 10 bits.
# Using the rightmost 8 bits as an 8-bit operand.
# Confirm this interpretation with faculty.

given_number = "1111110110"
eight_bit_number = given_number[-8:]

print("Question 2(a)")
print("Given number:", given_number)
print("8-bit operand used:", eight_bit_number)

logical_left_shift(eight_bit_number, 2)


# Question 2(b)
print("\nQuestion 2(b)")

logical_right_shift("10010100", 2)
