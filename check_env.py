def check(module):
    try:
        __import__(module)
        print(f"[+] {module} OK")
    except ImportError:
        print(f"[-] {module} MISSING")

print("=== Python Modules ===")
check("pwn")
check("ropper")
check("capstone")
check("angr")
check("unicorn")
check("keystone")

print("\n=== System Tools ===")
import os

tools = ["gdb", "checksec", "file", "ldd", "objdump", "strings", "nc"]

for t in tools:
    if os.system(f"which {t} > /dev/null 2>&1") == 0:
        print(f"[+] {t} OK")
    else:
        print(f"[-] {t} MISSING")
