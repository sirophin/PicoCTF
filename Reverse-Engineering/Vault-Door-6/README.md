# Vault Door 6

**Platform:** picoCTF 2019  
**Category:** Reverse Engineering  
**Difficulty:** Medium

## Approach

The Java source code uses XOR encryption with a fixed key `0x55` to validate the password.

By applying the XOR operation again with the same key, I reconstructed the original password from the given hexadecimal byte array.

## Python Automation

```python
myBytes = [
    0x3b, 0x65, 0x21, 0x0a, 0x38, 0x00, 0x36, 0x1d,
    0x0a, 0x3d, 0x61, 0x27, 0x11, 0x66, 0x27, 0x0a,
    0x21, 0x1d, 0x61, 0x3b, 0x0a, 0x2d, 0x65, 0x27,
    0x0a, 0x65, 0x36, 0x37, 0x62, 0x65, 0x60, 0x30
]

key = 0x55

password = ""

for value in myBytes:
    decoded = value ^ key
    password += chr(decoded)

print("[+] Decoded Password:", password)
print("[+] Flag: academy{" + password + "}")
```

## Execution

```bash
python3 solve.py
```

## Flag

```text
academy{n0t_mUcH_h4rD3r_tH4n_x0r_0cb705e}
```

## Key Learnings

- Understand hexadecimal byte representation.
- Learn how XOR encryption works.
- Reverse XOR using the same key.
- Automate byte-to-character conversion using Python.
