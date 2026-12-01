# Vault Door 1

**Platform:** picoCTF 2019  
**Category:** Reverse Engineering  
**Difficulty:** Medium

### Approach

Analyzed `VaultDoor1.java` and found multiple `charAt()` comparisons inside `checkPassword()`.

Each comparison reveals a character at a specific index. By arranging the characters in ascending index order, I reconstructed the original password.

### Python Automation

Created a Python script to extract character-index pairs using Regex and automatically reconstruct the password.

**solve.py**

```python
import re

with open("VaultDoor1.java", "r") as file:
    source = file.read()

matches = re.findall(
    r"password\.charAt\((\d+)\)\s*==\s*'([^']*)'",
    source
)

password = [""] * 32

for index, character in matches:
    password[int(index)] = character

result = "".join(password)

print("[+] Password:", result)
print("[+] Flag: academy{" + result + "}")
```

### Execution

```bash
python3 solve.py
```

### Flag

```text
academy{d35cr4mbl3_tH3_cH4r4cT3r5_d66e42}
```

### Key Learnings

- Java `charAt()` and string indexing.
- Static source code analysis.
- Python Regex automation.
- Password reconstruction.
