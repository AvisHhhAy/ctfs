
print("Reading shellcode from shell.bin...")
with open("shell.bin", "rb") as f:
    shellcode = f.read()

# \x format
hex_string = ''.join(f'\\x{b:02x}' for b in shellcode)

print(hex_string)
print("\nLength:", len(shellcode))