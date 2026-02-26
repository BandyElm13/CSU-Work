#include <sys/wait.h>
#include <sys/mman.h>
#include <string.h>
#include <unistd.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/types.h>
#include <sys/shm.h>



typedef struct {
int result;
char word[4092];
} shared_mem_t;

void handle_error(const char *msg);

int main(int argc, char *argv[]) {
    if(argc < 2) {
        printf("Usage: %s <word1> <word2> ...\n", argv[0]);
        exit(1);
    }
    int n = argc -1;
    int pipes[n][2];
    pid_t pids[n];
    shared_mem_t *shm_segment[n];
    char shm_names[n][18];
    int shm_fds[n];

    for(int i = 0; i < n; i++) {
        if(pipe(pipes[i]) == -1) {
            handle_error("pipe");
        }
        sprintf(shm_names[i], "/shm%d", getpid() + i);

        int shm_fd = shm_open(shm_names[i], O_CREAT | O_RDWR, 0666);
        if(shm_fd == -1) {
            handle_error("shm_open");
        }
        if(ftruncate(shm_fd, sizeof(shared_mem_t)) == -1) {
            handle_error("ftruncate");
        }
        shm_segment[i] = mmap(NULL, sizeof(shared_mem_t), PROT_READ | PROT_WRITE, MAP_SHARED, shm_fd, 0);
        if(shm_segment[i] == MAP_FAILED) {
            handle_error("mmap");
        }
        shm_fds[i] = shm_fd;

        shm_segment[i]->result = -1;
        strncpy(shm_segment[i]->word, argv[i + 1], 4091);

        pids[i] = fork();
        if(pids[i] == -1) {
            handle_error("fork");
        }
        if(pids[i] == 0) {
            close(pipes[i][1]);
            char fd_str[10];
            sprintf(fd_str, "%d", pipes[i][0]);
            execl("./palindrome", "palindrome", fd_str, NULL);
            handle_error("execl");
        } else {
            close(pipes[i][0]);
            printf("Manager: forked process with ID %d.\n", pids[i]);
            write(pipes[i][1], shm_names[i], 18);
            printf("Manager: wrote shm name to pipe (%ld bytes)\n",strlen(shm_names[i]));
            close(pipes[i][1]);
        }
    }

    for(int i = 0; i < n; i++) {
        waitpid(pids[i], NULL, 0);
        printf("Manager: waiting on child process ID %d...\n", pids[i]);
        
        printf("Manager: result %d read from shared memory. \"%s\" %s a palindrome.\n"
            ,shm_segment[i]->result, shm_segment[i]->word,shm_segment[i]->result == 1 ? "is" : "is not");
        munmap(shm_segment[i], sizeof(shared_mem_t));
        close(shm_fds[i]);
        shm_unlink(shm_names[i]);
    }
    printf("Manager: exiting.\n");
    return 0;
}

//error handing here
void handle_error(const char *msg) {
    perror(msg);
    exit(1);
}