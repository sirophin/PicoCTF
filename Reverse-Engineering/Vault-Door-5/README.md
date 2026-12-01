# Vault Door 5

**Platform:** picoCTF 2019  
**Category:** Reverse Engineering  
**Difficulty:** Medium

## Approach

The Java source code uses two encoding techniques: Base64 and URL encoding.

The expected string is divided into three Base64-encoded sections. I decoded each section individually and then applied URL decoding to recover the original password characters.

## Solution Steps

**Step 1: Identify the encoded sections**

The Java source contains three concatenated strings:

```text
JTYzJTMwJTZlJTc2JTMzJTcyJTc0JTMxJTZlJTY3JTVm
JTY2JTcyJTMwJTZkJTVmJTYyJTYxJTM1JTY1JTVmJTM2
JTM0JTVmJTY1JTMzJTM0JTMwJTYzJTMzJTY1JTY0
```

**Step 2: Decode each Base64 section**

Use an online Base64 decoder or Python's Base64 decoding function.

- First section:

```text
%63%30%6e%76%33%72%74%31%6e%67%5f
```

- Second section:

```text
%66%72%30%6d%5f%62%61%35%65%5f%36
```

- Third section:

```text
%34%5f%65%33%34%30%63%33%65%64
```

**Step 3: Apply URL decoding**

Decode each of the three outputs using a URL decoder.

- First part:

```text
c0nv3rt1ng_
```

- Second part:

```text
fr0m_ba5e_6
```

- Third part:

```text
4_e340c3ed
```

**Step 4: Concatenate the decoded parts**

```text
c0nv3rt1ng_ + fr0m_ba5e_6 + 4_e340c3ed
```

Final password:

```text
c0nv3rt1ng_fr0m_ba5e_64_e340c3ed
```

## Flag

```text
academy{c0nv3rt1ng_fr0m_ba5e_64_e340c3ed}
```

## Key Learnings

- Understand Base64 decoding.
- Identify URL-encoded hexadecimal values.
- Reverse multiple encoding layers.
- Reconstruct passwords by combining decoded sections.
