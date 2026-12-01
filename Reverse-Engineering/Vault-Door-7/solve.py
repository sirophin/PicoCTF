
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
    # Convert decimal integer into 4 big-endian bytes
    decoded = value.to_bytes(4, byteorder="big")

    # Convert bytes into ASCII characters
    password += decoded.decode("ascii")

print("[+] Decoded Password:", password)
print("[+] Flag: academy{" + password + "}")
