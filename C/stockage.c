#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <stdlib.h>
#include <dirent.h>
#include <sys/statvfs.h>
#include "fonction.h"

void lire_stockage(double *total, double *used)
{
    struct statvfs stat;

    statvfs("/", &stat);

    unsigned long total_bytes = stat.f_frsize * stat.f_blocks;
    unsigned long free_bytes  = stat.f_frsize * stat.f_bfree;

    *total = (double)total_bytes;
    *used  = (double)(total_bytes - free_bytes);
}

double bytes_to_gb(double b) 
{
    return b / 1024 / 1024 / 1024;
}