
def to_binary(n):
    return format(n & 0xFFFF, '016b')


def add_16bit(a, b):
    print("First operand:", format(a & 255, '08b'), "=", a)
    print("Second operand:", format(b & 255, '08b'), "=", b)

    a16 = a & 0xFFFF
    b16 = b & 0xFFFF

    result = (a16 + b16) & 0xFFFF

    if result >= 32768:
        decimal_result = result - 65536
    else:
        decimal_result = result

    overflow = ((a16 >> 15) == (b16 >> 15)
                and (a16 >> 15) != (result >> 15))

    print("Binary result:", to_binary(result))
    print("Decimal result:", decimal_result)
    print("Overflow:", "Yes" if overflow else "No")


print("(a) 24 + (+17)")
add_16bit(24, 17)

print("\n(b) (-25) + (-18)")
add_16bit(-25, -18)
