#include <stdio.h>
#include "MemoryManager.h"
#include <math.h>
#include <stdlib.h>

// int main() {
//     int test1 = random(2,10);
//     printf("test1 retuns %d\n", test1);
// }

static int memory_alo = 0;

//generate a random value between lower and upperbound
int random_in_range(int lower_bound, int upper_bound) {
    return ((rand() % (upper_bound - lower_bound)) + lower_bound);
}

//checks if a current size in an iteration to see if it has a memmory allocation
int* safe_malloc(int size) {
    int* ptr = (int*)malloc(size * sizeof(int));
    if(ptr == NULL) {
        printf("[MemoryMangager] ERROR: Memory allocation failed!\n");
        exit(EXIT_FAILURE);
    }
    return ptr;
}

//when a size is allocated update to memmor, allocate counter + 1
int* tracked_malloc(int size) {
    int* ptr = safe_malloc(size);
    memory_alo++;
    return ptr;
}

//when a size leave memmoy the counter decrease - 1 useing free
void tracked_free(void* ptr, int size) {
    if(ptr != NULL) {
        free(ptr);
        memory_alo--;
    }
}

//checks if the squared number multiply by itself is equal to
int count_perfect_square(int* array, int arraySize) {
    int count = 0;
    for(int i = 0; i < arraySize; i++) {
        int squaredValue = (int )sqrt(array[i]);
        if(squaredValue * squaredValue == array[i]) {
            count++;
        }
    }

    return count;
}
//get a running some for all rations of arrays square=/nonsquare rations
float get_running_ratio(void) {
    float maxRatio = 0.0;
    int maxIteration = 0;
    int iterations = random_in_range(50, 200);
    float runningSum = 0.0;

    printf("[MemoryManager] Number of iterations is: %d\n", iterations);

    for(int i = 0; i < iterations; i++) {
        int arraySize = random_in_range(50, 200);
        int* array = tracked_malloc(arraySize);

        for(int j = 0; j < arraySize; j++) {
            array[j] = random_in_range(50,200);
        }

        int squaresCount = count_perfect_square(array, arraySize);
        int nonSquarescount = arraySize - squaresCount;
        float ratio = (nonSquarescount == 0) ? 0.0 : (float)squaresCount / nonSquarescount;
        runningSum += ratio;

        if(ratio > maxRatio) {
            maxRatio = ratio;
            maxIteration = i;
        }

        tracked_free(array, arraySize);
    }

    printf("[MemoryManager] Iteration with MAX perfect_sqr/non_perfect_sqr ration: %d\n", maxIteration);

    print_memory_info();

    return runningSum / iterations;
}

//checks for a memmory all memory allogations are intacks. If 0 is dedeted then a memmory leak has accures, thorw a warning to the user
void print_memory_info(void) {
    if(memory_alo == 0){
    printf("[MemoryManager] WARNING: Potential memory leak detected! \n");
    printf("[MemoryManager] Final summary - %d memory blocks still allocated\n", memory_alo);
    } else {
        printf("[MemoryManager] Final summary - 0 memory blocks still allocated \n");
        printf("[MemoryManager] All memory successfully freed \n");
    }
    
}

