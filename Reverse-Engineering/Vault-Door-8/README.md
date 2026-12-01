# Vault Door 8

**Category:** Reverse Engineering  
**Difficulty:** Medium

## Approach

The challenge validates a password by scrambling each character using multiple bit-swapping operations.

The `switchBits()` function exchanges two bit positions in a character. The `scramble()` function applies eight such swaps in a specific order.

The `checkPassword()` function compares the scrambled password against a predefined `expected` array.

To recover the original password, we reverse the bit-swapping operations in the opposite order.

## Solution

### 1. Identify the expected values

The `expected` array contains 32 hexadecimal values, each representing one scrambled character.

### 2. Reverse the bit swaps

Since swapping two bits is a reversible operation, we can apply the same swaps in reverse order to recover the original character.

### 3. Automate the process

Create a Python script named `solve.py`:

```python
expected = [
    0xF4, 0xC0, 0x97, 0xF0, 0x77, 0x97, 0xC0, 0xE4,
    0xF0, 0x77, 0xA4, 0xD0, 0xC5, 0x77, 0xF4, 0x86,
    0xD0, 0xA5, 0x45, 0x96, 0x27, 0xB5, 0x77, 0xD0,
    0xC1, 0xB4, 0xC0, 0xA5, 0xE0, 0xA5, 0xD0, 0xD0
]

def switch_bits(c, p1, p2):
    bit1 = (c >> p1) & 1
    bit2 = (c >> p2) & 1

    if bit1 != bit2:
        c ^= (1 << p1) | (1 << p2)

    return c

# Original scrambling order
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

for value in expected:
    for p1, p2 in reversed(swaps):
        value = switch_bits(value, p1, p2)

    password += chr(value)

print("[+] Decoded Password:", password)
print("[+] Flag: academy{" + password + "}")
```

## Execution

Run the script:

```bash
python3 solve.py
```

### Output

```text
[+] Decoded Password: s0m3_m0r3_b1t_sh1fTiNg_14c0f2f11
[+] Flag: academy{s0m3_m0r3_b1t_sh1fTiNg_14c0f2f11}
```

## Flag

```text
academy{s0m3_m0r3_b1t_sh1fTiNg_14c0f2f11}
```

## Key Learnings

- Understand bitwise operations and bit positions.
- Learn how to swap individual bits in a character.
- Understand why reversible operations must be applied in reverse order.
- Use Python to automate bit manipulation and password recovery.
