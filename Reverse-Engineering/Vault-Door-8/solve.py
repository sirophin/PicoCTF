
# Vault Door 8 - Automated Solver

expected = [
    0xF4, 0xC0, 0x97, 0xF0, 0x77, 0x97, 0xC0, 0xE4,
    0xF0, 0x77, 0xA4, 0xD0, 0xC5, 0x77, 0xF4, 0x86,
    0xD0, 0xA5, 0x45, 0x96, 0x27, 0xB5, 0x77, 0xD0,
    0xC1, 0xB4, 0xC0, 0xA5, 0xE0, 0xA5, 0xD0, 0xD0
]

# Swap two bits in a byte
def switch_bits(c, p1, p2):
    bit1 = (c >> p1) & 1
    bit2 = (c >> p2) & 1

    if bit1 != bit2:
        c ^= (1 << p1) | (1 << p2)

    return c


# Original scrambling operations
swaps = [
    (1, 2),
    (0, 3),
    (5, 6),
    (4, 7),
    (0, 1),
    (3, 4),
    (2, 5),
    (6, 7)
]

password = ""

# Reverse the operations in reverse order
for value in expected:
    for p1, p2 in reversed(swaps):
        value = switch_bits(value, p1, p2)

    password += chr(value)

print("[+] Decoded Password:", password)
print("[+] Flag: academy{" + password + "}")
