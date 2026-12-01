# Bit-O-Asm-4

**Category:** Reverse Engineering  
**Difficulty:** Easy

## Approach

The assembly code initializes a value, compares it with a constant, and performs an arithmetic operation based on a conditional jump.

The important instructions are:

```asm
mov DWORD PTR [rbp-0x4],0x9fe1a
cmp DWORD PTR [rbp-0x4],0x2710
jle 0x55555555514e
sub DWORD PTR [rbp-0x4],0x65
jmp 0x555555555152
```

## Solution

Convert the hexadecimal values into decimal:

```text
0x9fe1a = 654874
0x2710  = 10000
0x65    = 101
```

The comparison checks whether:

```text
654874 <= 10000
```

The condition is false, so the program executes the subtraction:

```text
654874 - 101 = 654773
```

The final value is moved into the EAX register.

## Flag

```text
academy{654773}
```

## Key Learning

- Understand the `cmp` instruction.
- Learn conditional branching using `jle`.
- Understand unconditional jumps using `jmp`.
- Trace program execution based on comparison results.
