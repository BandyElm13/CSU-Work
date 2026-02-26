#include <sys/wait.h>
#include <sys/mman.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <sys/shm.h>

typedef struct {
int result;
char word[4092];
} shared_mem_t;

void handle_error(const char *msg);

int is_Palindrome(const char *word) {
    int length = strlen(word);
    for(int i = 0; i < length / 2; i++) {
        if(word[i] != word[length - 1 - i]) {
            return 0;
        }
    }
    return 1;
}

int main(int argc, char *argv[]) {
    if(argc != 2) {
        printf("Usage: %s <pipe_fd> ...\n", argv[0]);
        exit(1);
    }
    int pipe_fd = atoi(argv[1]);
    char shm_name[18];
    read(pipe_fd, shm_name, 18);
    close(pipe_fd);

    int shm_fd = shm_open(shm_name, O_RDWR, 0666);
    if(shm_fd == -1) {
        handle_error("shm_open");
    }
    shared_mem_t *shm = mmap(NULL, sizeof(shared_mem_t), PROT_READ | PROT_WRITE, MAP_SHARED, shm_fd, 0);
    if(shm == MAP_FAILED) {
        handle_error("mmap");
    }

    printf("Palindrome process [%d]: starting.\n", getpid());
    printf("Palindrome process [%d]: read word \"%s\" from shared memory\n", getpid(), shm->word);
    int result = is_Palindrome(shm->word);
    printf("Palindrome process [%d]: %s *IS%s* a palindrome\n", getpid(),shm->word, result ? "" : " NOT");
    shm->result = result;
    printf("Palindrome process [%d]: wrote result (%d) to shared memory.\n", getpid(), result);

    munmap(shm, sizeof(shared_mem_t));
    close(shm_fd);
    return 0;
}

void handle_error(const char *msg) {
    perror(msg);
    exit(1);
}