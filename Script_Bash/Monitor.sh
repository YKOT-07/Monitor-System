
#!/bin/bash
lire_cpu() {
    read cpu user nice system idle iowait irq softirq steal guest guest_nice < /proc/stat

    total=$((user + nice + system + idle + iowait + irq + softirq + steal))

    echo "$total $idle"
}

calcul_cpu() {

    read t1 i1 < <(lire_cpu)

    sleep 1

    read t2 i2 < <(lire_cpu)

    dt=$((t2 - t1))
    di=$((i2 - i1))

    cpu=$(awk "BEGIN { printf \"%.2f\", (($dt - $di) / $dt) * 100 }")

    echo "$cpu"
}

lire_memoire() {

    mem_total=$(grep MemTotal /proc/meminfo | awk '{print $2}')
    mem_avail=$(grep MemAvailable /proc/meminfo | awk '{print $2}')

    mem_used=$((mem_total - mem_avail))

    echo "$mem_total $mem_used"
}

lire_stockage() {

    total=$(df / | awk 'NR==2 {print $2}')
    used=$(df / | awk 'NR==2 {print $3}')

    echo "$total $used"
}

kb_to_go() {
    awk "BEGIN { printf \"%.2f\", $1/1024/1024 }"
}

lister_processus() {

    echo -e "\n-----------------------------------"   
    echo -e "PID\tNOM\tETAT\tMEM(kB)"
    echo "-----------------------------------"

    for pid in /proc/[0-9]*; do

        pid=${pid##*/}

        if [ -f /proc/$pid/status ]; then

            name=$(grep "Name:" /proc/$pid/status 2>/dev/null | awk '{print $2}')
            state=$(grep "State:" /proc/$pid/status 2>/dev/null | awk '{print $2}')
            mem=$(grep "VmRSS:" /proc/$pid/status 2>/dev/null | awk '{print $2}')

            if [ -z "$mem" ]; then
                mem=0
            fi

            echo -e "$pid\t$name\t$state\t$mem"

        fi
    done
}

while true; do
    clear

    echo "=== MONITEUR SYSTEME ==="
    echo ""

    # CPU
    cpu=$(calcul_cpu)
    echo "CPU : $cpu %"

    # RAM
    read mem_total mem_used < <(lire_memoire)
    echo -n "RAM : "
    kb_to_go $mem_used
    echo -n " Go / "
    kb_to_go $mem_total
    echo " Go"

    # STOCKAGE
    read disk_total disk_used < <(lire_stockage)
    echo -n "DISK : "
    kb_to_go $disk_used
    echo -n " Go / "
    kb_to_go $disk_total
    echo -n " Go"

    # PROCESSUS
    lister_processus

    sleep 1

done