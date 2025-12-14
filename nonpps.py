input_data = [
    [1, 0, 10, 3],
    [2, 2, 5, 1],
    [3, 3, 2, 4],
    [4, 5, 8, 2]
]
NOP = len(input_data)

processes = []
i = 0
while i < NOP:
    pid, at, bt, p = input_data[i]
    processes.append([pid, at, bt, p, bt, 0, 0, 0, 0]) 
    i += 1

current_time = 0
completed_count = 0
ready_queue = []
results_dict = {}
total_wt = 0
total_tat = 0

processes.sort(key=lambda x: x[1])

while completed_count < NOP:
    
    ready_queue = []
    i = 0
    while i < NOP:
        p = processes[i]
        if p[1] <= current_time and p[8] == 0:
            ready_queue.append((p[3], p[1], p[0], i)) 
        i += 1
        
    if ready_queue:
        ready_queue.sort() 
        
        min_index = ready_queue[0][3]
        current_process = processes[min_index]
        
        pid, at, bt = current_process[0], current_process[1], current_process[2]

        if current_time < at:
            current_time = at

        ct = current_time + bt
        
        current_time = ct
        
        tat = ct - at
        wt = tat - bt
        
        current_process[5] = ct
        current_process[6] = tat
        current_process[7] = wt
        current_process[8] = 1 
        
        completed_count += 1
        
        results_dict[pid] = {'AT': at, 'BT': bt, 'P': current_process[3], 'CT': ct, 'TAT': tat, 'WT': wt}

    else:
        next_arrival = float('inf')
        i = 0
        while i < NOP:
            p = processes[i]
            if p[8] == 0 and p[1] > current_time:
                if p[1] < next_arrival:
                    next_arrival = p[1]
            i += 1
        
        if next_arrival != float('inf'):
            current_time = next_arrival
        else:
            break

print("\nPID\tAT\tBT\tPriority\tCT\tTAT\tWT")

output_pids = sorted(results_dict.keys())
i = 0
while i < len(output_pids):
    pid = output_pids[i]
    r = results_dict[pid]
    
    print(f"{pid}\t{r['AT']}\t{r['BT']}\t{r['P']}\t\t{r['CT']}\t{r['TAT']}\t{r['WT']}")
    i += 1

print("\n--- Summary ---")
if NOP > 0:
    avg_tat = total_tat / NOP
    avg_wt = total_wt / NOP
    print("Average Turn Around Time: {:.2f}".format(avg_tat))
    print("Average Waiting Time: {:.2f}".format(avg_wt))

print("\n")