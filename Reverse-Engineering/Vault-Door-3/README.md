# Vault Door 3

**Category:** Reverse Engineering  
**Difficulty:** Medium

## Approach

The Java program transforms the input password into a character buffer using four different index operations before comparing it with a hardcoded string.

Instead of guessing the password, I reversed each index mapping to reconstruct the original 32-character password.

## Python Automation

```python
target = "jU5t_a_sna_3lpm10g747_u_4_m7re49"

password = [""] * 32

# First 8 characters remain unchanged
for i in range(8):
    password[i] = target[i]

# Reverse mapping for positions 8–15
for i in range(8, 16):
    password[23 - i] = target[i]

# Reverse mapping for even positions
for i in range(16, 32, 2):
    password[46 - i] = target[i]

# Odd positions remain unchanged
for i in range(31, 16, -2):
    password[i] = target[i]

result = "".join(password)

print("[+] Password:", result)
print("[+] Flag: academy{" + result + "}")
```

## Execution

```bash
python3 solve.py
```

## Flag

```text
academy{jU5t_a_s1mpl3_an4gr4m_4_u_777e09}
```

## Key Learnings

- Reverse array-index transformations.
- Understand character mapping in Java.
- Use Python to automate password reconstruction.
- Apply static analysis to reverse engineering challenges.
