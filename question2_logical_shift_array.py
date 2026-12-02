
def left_shift(n, positions):
    print("Original number:", format(n, '08b'))

    for i in range(positions):
        n = (n << 1) & 255
        print("After shift", i + 1, ":", format(n, '08b'))

    print("Final result:", format(n, '08b'))


def right_shift(n, positions):
    print("Original number:", format(n, '08b'))

    for i in range(positions):
        n = n >> 1
        print("After shift", i + 1, ":", format(n, '08b'))

    print("Final result:", format(n, '08b'))


print("(a) Logical Left Shift")
left_shift(int("11110110", 2), 2)

print("\n(b) Logical Right Shift")
right_shift(int("10010100", 2), 2)
