# Computer Architecture - 25AIM34
# Question 1: Signed Binary Arithmetic
# Using 16-bit 2's Complement Representation

BITS = 16
MASK = (1 << BITS) - 1


# Function to convert decimal into binary
def to_binary(number, bits):
    return format(number & ((1 << bits) - 1),
                  '0{}b'.format(bits))


# Function to convert binary value into signed decimal
def to_signed(value, bits):
    if value & (1 << (bits - 1)):
        return value - (1 << bits)
    return value


# Function to perform signed binary addition
def signed_addition(a, b):

    print("\nOperands:", a, "and", b)

    # Display 8-bit representations
    print("8-bit A:", to_binary(a, 8))
    print("8-bit B:", to_binary(b, 8))

    # Convert operands into 16-bit representation
    a16 = a & MASK
    b16 = b & MASK

    print("16-bit A:", to_binary(a16, 16))
    print("16-bit B:", to_binary(b16, 16))

    # Perform 16-bit addition
    result = (a16 + b16) & MASK

    # Convert result into signed decimal
    decimal_result = to_signed(result, BITS)

    # Check arithmetic overflow
    sign_a = (a16 >> 15) & 1
    sign_b = (b16 >> 15) & 1
    sign_result = (result >> 15) & 1

    overflow = (sign_a == sign_b) and (sign_result != sign_a)

    # Display results
    print("16-bit Result:", to_binary(result, 16))
    print("Decimal Result:", decimal_result)

    print("Arithmetic Overflow:",
          "Yes" if overflow else "No")


# Expression (a)
print("Expression (a): 24 + (+17)")
signed_addition(24, 17)

# Expression (b)
print("\nExpression (b): (-25) + (-18)")
signed_addition(-25, -18)
