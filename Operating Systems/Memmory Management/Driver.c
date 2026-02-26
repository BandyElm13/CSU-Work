#include "MemoryManager.h"
#include <stdlib.h>
#include <stdio.h>

int main(int argc, char*argv[]) {
    if(argc != 2) {
        return EXIT_FAILURE;
    }

    int seed = atoi(argv[1]);
    srand(seed);
    printf("[Driver] With seed:%d\n", seed);

    float ratio = get_running_ratio();

    printf("[Driver] AVG perfect_sqr/non_perfect_sqr ratio: %f\n", ratio);

    return EXIT_SUCCESS;
}

//methods
 //*