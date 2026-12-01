# Bit-O-Asm-3

**Category:** Reverse Engineering  
**Difficulty:** Easy

## Approach

The assembly code performs multiplication and addition using values stored in local memory locations.

The important instructions are:

```asm
mov DWORD PTR [rbp-0xc],0x9fe1a
mov DWORD PTR [rbp-0x8],0x4
mov eax,DWORD PTR [rbp-0xc]
imul eax,DWORD PTR [rbp-0x8]
add eax,0x1f5
```

## Solution

Convert the hexadecimal values into decimal:

```text
0x9fe1a = 654874
0x4     = 4
0x1f5   = 501
```

Perform the operations:

```text
EAX = 654874 × 4
EAX = 2619496

EAX = 2619496 + 501
EAX = 2619997
```

Therefore, the final value of the EAX register is `2619997`.

## Flag

```text
academy{2619997}
```

## Key Learning

- Understand the `mov` instruction.
- Learn signed multiplication using `imul`.
- Understand arithmetic operations on CPU registers.
- Convert hexadecimal values into decimal.
