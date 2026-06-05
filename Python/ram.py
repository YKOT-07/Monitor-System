def lire_memoire():
    mem_total = 0
    mem_available = 0
    with open("/proc/meminfo", "r") as fichier:
        for ligne in fichier:
            if ligne.startswith("MemTotal"):
                mem_total = int(ligne.split()[1])
            elif ligne.startswith("MemAvailable"):
                mem_available = int(ligne.split()[1])
    mem_utilisee = mem_total - mem_available
    return mem_total, mem_utilisee