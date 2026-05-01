#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <arpa/inet.h>
#include <unistd.h>
#include <fcntl.h>
#define PATH "/home/avishh/code/ctfs/input2prog" 

int main(int argc, char** argv)
{
        char* newArgv[100];
        char* newEnvp[2];


        // argv
        for(int i=1; i<100; i++){
                newArgv[i] = "\x00";
        }
        newArgv[0] = PATH;
        newArgv['B'] = "\x20\x0a\x0d";
        newArgv['C'] = "8085";
        newArgv[100] = NULL;


        //stdio, fd manipulation
        int newStdin = open("./newStdin", O_RDWR | O_CREAT,00777);
        int newStderr = open("./newStderr", O_RDWR | O_CREAT,00777);
        write(newStdin, "\x00\x0a\x00\xff", 4);
        write(newStderr, "\x00\x0a\x02\xff", 4);
        lseek(newStdin, 0, SEEK_SET);
        lseek(newStderr, 0, SEEK_SET);
        dup2(newStdin, 0);
        dup2(newStderr, 2);

        // env
        newEnvp[0] = "\xde\xad\xbe\xef=\xca\xfe\xba\xbe";
        newEnvp[1] = NULL;



        // file
        unlink("./\x0a");
        int newLine = open("./\x0a", O_RDWR | O_CREAT,00777);
        write(newLine, "\x00\x00\x00\x00", 4);
        

        // network
        //using nc locally to send the correct input to the server
        //nc   localhost 8087 < input2net       
        


        if(execve(PATH, newArgv, newEnvp) == -1){
                perror("execve");
        }
        if(close(newLine) == -1){
                perror("close");
        }
        else
        printf("newLine closed successfully\n");


        return 0;

}

