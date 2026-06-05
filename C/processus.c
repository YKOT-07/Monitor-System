#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <stdlib.h>
#include <dirent.h>
#include <sys/statvfs.h>
#include "fonction.h"

void lire_processus() 
{
    DIR *dir = opendir("/proc");

    struct dirent *entry;

    printf("\nPID\tNOM\tETAT\tMEM(kB)\n\n");

    while ((entry = readdir(dir)) != NULL)
    {
        if (entry->d_type == DT_DIR) 
        {
            char *name = entry->d_name;

            // vérifier si PID
            if (name[0] >= '0' && name[0] <= '9') 
            {
                char path[256];
                sprintf(path, "/proc/%s/status", name);

                FILE *file = fopen(path, "r");
                if (!file) continue;

                char line[256];
                char pname[64] = "";
                char state[16] = "";
                int mem = 0;

                while (fgets(line, sizeof(line), file)) 
                {
                    if (strncmp(line, "Name:", 5) == 0)
                        sscanf(line, "Name: %s", pname);

                    if (strncmp(line, "State:", 6) == 0)
                        sscanf(line, "State: %s", state);

                    if (strncmp(line, "VmRSS:", 6) == 0)
                        sscanf(line, "VmRSS: %d", &mem);
                }

                fclose(file);

                printf("%s\t%s\t%s\t%d\n", name, pname, state, mem);
            }
        }
    }

    closedir(dir);
}