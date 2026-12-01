# Vault Door 4 - Byte Decoder

myBytes = [
    106, 85, 53, 116, 95, 52, 95, 98,
    0x55, 0x6e, 0x43, 0x68, 0x5f, 0x30, 0x66, 0x5f,
    0o142, 0o131, 0o164, 0o63, 0o163, 0o137, 0o61, 0o63,
    ord('6'), ord('a'), ord('a'), ord('f'),
    ord('3'), ord('7'), ord('0'), ord('3')
]

password = ''.join(chr(value) for value in myBytes)

print("[+] Decoded Password:", password)
print("[+] Flag: academy{" + password + "}")
