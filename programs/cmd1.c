#include <stdio.h>
#include <string.h>

int filter(char* cmd){
        int r=0;
        r += strstr(cmd, "flag")!=0;
        printf("filter result: %d\n", r);
        r += strstr(cmd, "sh")!=0;
        printf("filter result: %d\n", r);
        r += strstr(cmd, "tmp")!=0;
        printf("filter result: %d\n", r);
        return r;
}
int main(int argc, char* argv[], char** envp){
        putenv("PATH=/thankyouverymuch");
        if(filter(argv[1])) return 0;
        printf("filter passed\n");
        setregid(getegid(), getegid());
        printf("executing: %s\n", argv[1]);
        system( argv[1] );
        return 0;
}