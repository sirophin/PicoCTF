# Bit-O-Asm-1

**Category:** Reverse Engineering  
**Difficulty:** Easy

## Approach

The challenge asks us to identify the value stored in the `EAX` register after executing the given assembly instructions.

The important instruction is:

```asm
mov eax, 0x30
```

This instruction directly assigns the hexadecimal value `0x30` to the `EAX` register.

## Solution

Convert the hexadecimal value into decimal:

```text
0x30 = 3 × 16 + 0 = 48
```

Therefore, the final value of the `EAX` register is `48`.

## Flag

```text
academy{48}
```

## Key Learning

- Understand the `mov` instruction in x86-64 assembly.
- Recognize hexadecimal values.
- Convert hexadecimal numbers into decimal.
