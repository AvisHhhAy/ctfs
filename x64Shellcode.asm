; =========================
; file: syscall.asm
; =========================
bits 64
global _start

section .text

_start:




    

    ;open(path,flags,mode)
    mov rax, 2  ; syscall: sys_open
    mov rdi, file_name ; path = file_name
    xor rsi, rsi  ;  0 flags : 0 for readonly
    xor rdx, rdx ; nada importante
    syscall
    cmp rax, 0
    jl Exit

    ;lets read(int fd, void buf[.count], size_t count):
    mov rdi, rax
    xor rax, rax
    mov rsi, buffer
    mov rdx, buffer_length
    syscall
    cmp rax, 0
    jle Exit

    ;write(1,buffer,len)
    mov rax, 1
    mov rsi, buffer
    mov rdi, 1
    mov rdx, buffer_length
    syscall
    cmp rax, 0
    jl Exit



   

Exit:

    

    ; exit(0)
    mov rax, 60         ; syscall: sys_exit
    xor rdi, rdi        ; status = 0
    syscall


section .data
message db "Hello, syscall world!", 10
message_len equ $ - message
buffer_length equ 100

file_name db "this_is_pwnable.kr_flag_file_please_read_this_file.sorry_the_file_name_is_very_loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo0000000000000000000000000ooooooooooooooooooooooo000000000000o0o0o0o0o0o0ong",0


section .bss
buffer resb 100
; (unused here, for uninitialized data)
; example:
; buffer resb 64