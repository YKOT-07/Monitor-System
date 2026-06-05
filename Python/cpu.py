import time

def lire_cpu():
    with open("/proc/stat", "r") as fichier:
        ligne = fichier.readline()
    valeurs = ligne.split()[1:]
    valeurs = [int(v) for v in valeurs]
    idle = valeurs[3]
    total = sum(valeurs)
    return total, idle

def calcul_cpu():
    ancien_total, ancien_idle = lire_cpu()
    time.sleep(1)
    nouveau_total, nouveau_idle = lire_cpu()
    delta_total = nouveau_total - ancien_total
    delta_idle = nouveau_idle - ancien_idle
    cpu = (delta_total - delta_idle) / delta_total * 100
    return cpu