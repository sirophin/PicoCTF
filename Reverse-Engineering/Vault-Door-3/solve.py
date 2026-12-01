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
