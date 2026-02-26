#ifndef MEMORYMANAGER_H
#define MEMORYMANAGER_H

float get_running_ratio(void);
int* tracked_malloc(int size);
void tracked_free(void* ptr, int size);
void print_memory_info(void);
int* safe_malloc(int size);
int random_in_range(int lower_bound, int upper_bound);
int count_perfect_square(int* array, int arraySize);

#endif // MEMORYMANGER_H
