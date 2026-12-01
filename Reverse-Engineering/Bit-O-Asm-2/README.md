# Bit-O-Asm-2

**Category:** Reverse Engineering  
**Difficulty:** Easy

## Approach

The assembly code stores a hexadecimal value in a local memory location and then loads that value into the `EAX` register.

The important instructions are:

```asm
mov DWORD PTR [rbp-0x4],0x9fe1a
mov eax,DWORD PTR [rbp-0x4]
```

The first instruction stores `0x9fe1a` in memory. The second instruction moves that stored value into the `EAX` register.

## Solution

Convert the hexadecimal value into decimal:

```text
0x9fe1a = 654874
```

Therefore, the final value of the `EAX` register is `654874`.

## Flag

```text
academy{654874}
```

## Key Learning

- Understand the `mov` instruction.
- Learn how values are stored in memory.
- Understand how values are loaded into CPU registers.
- Convert hexadecimal numbers into decimal.
