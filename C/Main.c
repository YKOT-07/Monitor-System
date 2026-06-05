#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <stdlib.h>
#include <dirent.h>
#include <sys/statvfs.h>
#include "fonction.h"

int main() 
{
    while (1) 
    {
        system("clear");

        printf("=== MONITEUR SYSTEME ===\n\n");

        float cpu = calcul_cpu();
        printf("CPU : %.2f %%\n", cpu);

        long mem_total, mem_used;
        lire_memoire(&mem_total, &mem_used);

        printf("RAM : %.2f Go / %.2f Go\n",
               kilobytes_to_gb(mem_used * 1024),
               kilobytes_to_gb(mem_total * 1024));

        double disk_total, disk_used;
        lire_stockage(&disk_total, &disk_used);

        printf("STOCKAGE : %.2f Go / %.2f Go\n",
               bytes_to_gb(disk_used),
               bytes_to_gb(disk_total));

        lire_processus();

        sleep(1);
    }

    return 0;
}