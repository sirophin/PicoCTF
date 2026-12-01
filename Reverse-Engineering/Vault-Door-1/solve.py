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
