import os

def lister_pids():
    pids = []
    for dossier in os.listdir("/proc"):
        if dossier.isdigit():
            pids.append(dossier)
    return pids

def lire_processus(pid):
    try:
        with open(f"/proc/{pid}/status", "r") as f:
            nom = ""
            etat = ""
            memoire = 0
            for line in f:
                if line.startswith("Name:"):
                    nom = line.split()[1]
                elif line.startswith("State:"):
                    etat = line.split()[1]
                elif line.startswith("VmRSS:"):
                    memoire = int(line.split()[1])
            return pid, nom, etat, memoire
    except:
        return None

def lister_processus():
    processus = []
    for pid in lister_pids():
        info = lire_processus(pid)
        if info is not None:
            processus.append(info)
    return processus