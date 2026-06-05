#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <stdlib.h>
#include <dirent.h>
#include <sys/statvfs.h>
#include "fonction.h"

void lire_cpu(long *total, long *idle) 
{
    FILE *file = fopen("/proc/stat", "r");

    if (!file) return;

    char cpu[5];
    long user, nice, system, idle_time;
    long iowait, irq, softirq, steal;

    fscanf(file, "%s %ld %ld %ld %ld %ld %ld %ld %ld", cpu, &user, &nice, &system, &idle_time, &iowait, &irq, &softirq, &steal);

    fclose(file);

    *idle = idle_time;
    *total = user + nice + system + idle_time + iowait + irq + softirq + steal;
}

float calcul_cpu() 
{
    long t1, i1, t2, i2;

    lire_cpu(&t1, &i1);
    sleep(1);
    lire_cpu(&t2, &i2);

    long dt = t2 - t1;
    long di = i2 - i1;

    if (dt == 0) return 0;

    return ((float)(dt - di) / dt) * 100;
}