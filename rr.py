import collections

quant = 2

input_data = [
    (0, 10),
    (0, 5),
    (0, 8),
    (0, 3),
    (0, 4)
]
NOP = len(input_data)

processes = []
i = 0
while i < NOP:
    at, bt = input_data[i]
    processes.append([i + 1, at, bt, bt, 0, 0, 0, 0])
    i += 1

current_time = 0
completed_count = 0
ready_queue = []
results_dict = {}
total_wt = 0
total_tat = 0

processes.sort(key=lambda x: x[1])

while completed_count < NOP:
    
    i = 0
    while i < NOP:
        p = processes[i]
        if p[1] <= current_time and p[7] == 0 and p[3] > 0:
            ready_queue.append(i)
            p[7] = 1
        i += 1
    
    if ready_queue:
        process_index = ready_queue.pop(0) 
        p = processes[process_index]
        
        time_to_run = min(quant, p[3])

        current_time += time_to_run
        p[3] -= time_to_run
        
        i = 0
        while i < NOP:
            p_check = processes[i]
            if p_check[1] <= current_time and p_check[7] == 0 and p_check[3] > 0:
                ready_queue.append(i)
                p_check[7] = 1
            i += 1

        if p[3] == 0:
            completed_count += 1
            
            p[4] = current_time
            p[5] = p[4] - p[1]
            p[6] = p[5] - p[2]
            
            total_wt += p[6]
            total_tat += p[5]
            
            results_dict[p[0]] = {'AT': p[1], 'BT': p[2], 'CT': p[4], 'TAT': p[5], 'WT': p[6]}

        else:
            ready_queue.append(process_index)
            
    else:
        earliest_arrival = float('inf')
        i = 0
        while i < NOP:
            p_check = processes[i]
            if p_check[3] > 0 and p_check[1] > current_time:
                if p_check[1] < earliest_arrival:
                    earliest_arrival = p_check[1]
            i += 1
            
        if earliest_arrival != float('inf'):
            current_time = earliest_arrival
        else:
            break

print("Time Quantum:", quant)
print("\nPID\tArrivalT\tBurstT\tCompletionT\tTAT\tWaitingT")

output_pids = sorted(results_dict.keys())

i = 0
while i < len(output_pids):
    pid = output_pids[i]
    r = results_dict[pid]
    
    print(f"{pid}\t\t{r['AT']}\t\t{r['BT']}\t\t{r['CT']}\t\t{r['TAT']}\t\t{r['WT']}")
    i += 1

print("\n--- Summary ---")
if NOP > 0:
    avg_tat = total_tat / NOP
    avg_wt = total_wt / NOP
    print("Average Turn Around Time: {:.2f}".format(avg_tat))
    print("Average Waiting Time: {:.2f}".format(avg_wt))
    print("\n")