import os

def lire_stockage():
    stats = os.statvfs("/")
    bloc_size = stats.f_frsize
    total_blocs = stats.f_blocks
    libre_blocs = stats.f_bfree
    total = bloc_size * total_blocs
    libre = bloc_size * libre_blocs
    utilise = total - libre
    return total, utilise