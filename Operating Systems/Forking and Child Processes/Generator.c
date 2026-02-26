#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
#include <stdlib.h>
#include <string.h>
FILE *file;

int main(int argc, char *argv[]) {
    file = fopen(argv[1], "r");

    char maxline[256];
    while (fgets(maxline, sizeof(maxline), file)) {
        maxline[strcspn(maxline,"\n")] = '\0';

        printf("===========================================\n");
        printf("Generator Process: Processing line \"%s\"\n", maxline);
        printf("===========================================\n");

        char *input_str = maxline;

        //odd pr even fork
        pid_t pid1 = fork();
        if (pid1 < 0) {
            perror("fork");
            continue;
        } else if(pid1 == 0) {
            execlp("./OddEven", "./OddEven", input_str);
            perror("execlp");
            exit(1);
        }
        printf("Waiting for the Child Process: (PID: %d)\n", pid1);
        int status1;
        waitpid(pid1, &status1, 0);
        int res1 = WEXITSTATUS(status1);
        printf("./OddEven Process finished (PID: %d). Returned %d\n\n", pid1, res1);

        char res1_str[20];
        sprintf(res1_str, "%d", res1);

        //pefect square or not a perfect square

        printf("===========================================\n");
        printf("Generator Process: Processing line \"%s\"\n", maxline);
        printf("===========================================\n");

        char *second_input_str = maxline;

           pid_t pid2 = fork();
        if (pid2 < 0) {
            perror("fork");
            continue;
        } else if(pid2 == 0) {
            execlp("./PerfectSquare", "./PerfectSquare", second_input_str);
            perror("execlp");
            exit(1);
        }
        printf("Waiting for the Child Process: (PID: %d)\n", pid2);
        int status2;
        waitpid(pid2, &status2, 0);
        int res2 = WEXITSTATUS(status2);
        printf("./PerfectSquare Process finished (PID: %d). Returned %d\n\n", pid2, res2);

        char res2_str[20];
        sprintf(res2_str, "%d", res2);

        //factorio

        printf("===========================================\n");
        printf("Generator Process: Processing line \"%s\"\n", maxline);
        printf("===========================================\n");

        char *third_input_str = maxline;

           pid_t pid3 = fork();
        if (pid3 < 0) {
            perror("fork");
            continue;
        } else if(pid3 == 0) {
            execlp("./Factorial", "./Factorial", third_input_str);
            perror("execlp");
            exit(1);
        }
        printf("Waiting for the Child Process: (PID: %d)\n", pid3);
        int status3;
        waitpid(pid3, &status3, 0);
        int res3 = WEXITSTATUS(status3);
        printf("./factorial Process finished (PID: %d). Returned %d\n\n", pid3, res3);

        char res3_str[20];
        sprintf(res2_str, "%d", res3);
    }


    fclose(file);
    return 0;


}