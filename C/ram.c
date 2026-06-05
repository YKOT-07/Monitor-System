#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <stdlib.h>
#include <dirent.h>
#include <sys/statvfs.h>
#include "fonction.h"

void lire_memoire(long *total, long *used) 
{
    FILE *file = fopen("/proc/meminfo", "r");

    if (!file) return;

    char line[256];
    long mem_total = 0, mem_avail = 0;

    while (fgets(line, sizeof(line), file)) {

        if (strncmp(line, "MemTotal:", 9) == 0)
            sscanf(line, "MemTotal: %ld", &mem_total);

        if (strncmp(line, "MemAvailable:", 13) == 0)
            sscanf(line, "MemAvailable: %ld", &mem_avail);
    }

    fclose(file);

    *total = mem_total;
    *used = mem_total - mem_avail;

}

double kilobytes_to_gb(double b) 
{
    return b / 1024 / 1024;
}