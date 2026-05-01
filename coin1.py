from pwn import *
COIN_WEIGHT = 10
context.log_level = 'debug'
ssh_con = ssh(host='pwnable.kr', user='coin1', password='guest',port=2222)
# for the ractual solution connect to the server using remote("localhost", 9007)  while being inside pwn connectioni (through some ctf )n istead of ssh_con.connect_remote('localhost', 9007) like did here...
p = ssh_con.connect_remote('localhost', 9007)
p.recvuntil(b'- Ready? starting in 3 sec... -').decode()

while True:
    print(p.recvuntil(b'N=',drop = True))
    n = int(p.recvuntil(b" ", drop=True).decode())
    
    p.recvuntil(b'C=',drop = True)
    c = int(p.recvuntil(b"\n", drop=True).decode())
    
    first = 0
    end = n-1

    for _ in range(c):
        mid = (first + end) //2

        
        chain = " ".join(map(str, range(first, mid+1)))
        p.sendline(chain.encode())

        weight = int(p.recvuntil(b"\n", drop=True).decode())

        expected_weight = (mid-first+1)*COIN_WEIGHT

        if weight == expected_weight:
             first = mid + 1
           
        else:
             end = mid

                       
    p.sendline(str(first).encode())
    p.recvline()
            
            
        




p.close()
ssh_con.close()
