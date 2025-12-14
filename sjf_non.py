process_data_raw = [
    [1, 1, 7],
    [2, 2, 5],
    [3, 3, 1],
    [4, 4, 2],
    [5, 5, 8]
]

processes = []
for p in process_data_raw:
    processes.append([p[0], p[1], p[2], p[2], 0, 0, 0, 0]) 

NUM_PROCESSES = len(processes)
current_time = 0
completed_count = 0
results_dict = {}
i = 0
p = None
min_index = -1
ready_queue = []
r = None

while completed_count < NUM_PROCESSES:
    
    ready_queue = []
    i = 0
    while i < NUM_PROCESSES:
        p = processes[i]
        if p[1] <= current_time and p[7] == 0:
            ready_queue.append((p[2], p[1], p[0], i)) 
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
        
        current_process[4] = ct
        current_process[5] = tat
        current_process[6] = wt
        current_process[7] = 1
        
        completed_count += 1
        
        results_dict[pid] = {'AT': at, 'BT': bt, 'CT': ct, 'TAT': tat, 'WT': wt}

    else:
        next_arrival = float('inf')
        i = 0
        while i < NUM_PROCESSES:
            p = processes[i]
            if p[7] == 0 and p[1] > current_time:
                if p[1] < next_arrival:
                    next_arrival = p[1]
            i += 1
        
        if next_arrival != float('inf'):
            current_time = next_arrival
        else:
            break

print("## Results of Non-Preemptive SJF Scheduling - Basic Code")
print("\nPID\tArrivalT\tBurstT\tCompletionT\tTAT\tWaitingT")

total_tat = 0
total_wt = 0
output_pids = sorted(results_dict.keys())

i = 0
while i < len(output_pids):
    pid = output_pids[i]
    r = results_dict[pid]
    
    print(f"{pid}\t\t{r['AT']}\t\t{r['BT']}\t\t{r['CT']}\t\t{r['TAT']}\t\t{r['WT']}")
    
    total_tat += r['TAT']
    total_wt += r['WT']
    i += 1

print("\n--- Summary ---")
if NUM_PROCESSES > 0:
    avg_tat = total_tat / NUM_PROCESSES
    avg_wt = total_wt / NUM_PROCESSES
    print("Average Turn Around Time: {:.2f}".format(avg_tat))
    print("Average Waiting Time: {:.2f}".format(avg_wt))