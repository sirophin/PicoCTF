# Vault Door 7

**Category:** Reverse Engineering  
**Difficulty:** Medium

## Approach

The Java source code validates a 32-character password by converting it into an array of eight integers.

Each integer represents four ASCII characters packed into a 32-bit value using bitwise shift and OR operations.

Instead of manually reversing these operations, we can automate the process using Python's `to_bytes()` method.

## Solution

The important part of the Java code is:

```java
x[i] = hexBytes[i*4]   << 24
     | hexBytes[i*4+1] << 16
     | hexBytes[i*4+2] << 8
     | hexBytes[i*4+3];
```

The integers are stored in big-endian order. Therefore, we can reverse the conversion using Python.

### solve.py

```python
values = [
    1096770097,
    1952395366,
    1600270708,
    1601398833,
    1716808014,
    1734293601,
    1717843045,
    1647785783
]

password = ""

for value in values:
    decoded = value.to_bytes(4, byteorder="big")
    password += decoded.decode("ascii")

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
[+] Decoded Password: A_b1t_0f_b1t_sh1fTiNg_8afd4eb777
[+] Flag: academy{A_b1t_0f_b1t_sh1fTiNg_8afd4eb777}
```

## Flag

```text
academy{A_b1t_0f_b1t_sh1fTiNg_8afd4eb777}
```

## Key Learning

- Understand bitwise left shifts (`<<`) and bitwise OR (`|`).
- Learn how ASCII characters can be packed into 32-bit integers.
- Understand big-endian byte ordering.
- Use Python's `int.to_bytes()` to reverse integer-to-byte conversions.
