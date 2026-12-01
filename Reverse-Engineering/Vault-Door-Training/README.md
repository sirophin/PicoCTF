# Vault Door Training

## Challenge Information

- **Platform:** picoCTF
- **Challenge:** Vault Door Training
- **Category:** Reverse Engineering
- **Difficulty:** Easy
- **Year:** 2019

## 1. Challenge Description

The challenge provides a Java source file (`VaultDoorTraining.java`). The objective is to inspect the source code and identify the password required to unlock the vault.

## 2. Initial Analysis

After examining the source code, I identified the `checkPassword()` method.

```java
public boolean checkPassword(String password) {
    return password.equals("w4rm1ng_Up_w1tH_jAv4_1633b42d7f1");
}
```

The method directly compares the user-provided password with a hardcoded string using Java's `equals()` method.

## 3. Approach

1. Opened and analyzed `VaultDoorTraining.java`.
2. Located the `checkPassword()` method.
3. Identified the hardcoded password inside the `equals()` comparison.
4. Recovered the password directly from the source code.
5. Added the required `academy{}` flag format.

## 4. Vulnerability / Concept

**Hardcoded Credentials**

Storing passwords directly in source code is insecure. Anyone who obtains access to the source code can extract the password without exploiting any complex vulnerability.

## 5. Flag

```text
academy{w4rm1ng_Up_w1tH_jAv4_1633b42d7f1}
```

## 6. Key Learnings

- Basic Java source code analysis.
- Understanding the `String.equals()` method.
- Identifying hardcoded credentials.
- Understanding why secrets should not be stored directly in source code.

## 7. Conclusion

This challenge demonstrates how sensitive credentials can be exposed through source code. Static analysis was sufficient to recover the password without executing the program.
