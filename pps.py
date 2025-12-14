import heapq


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
current_running_index = -1

processes.sort(key=lambda x: x[1])

while completed_count < NOP:
    
    i = 0
    while i < NOP:
        p = processes[i]
        if p[1] <= current_time and p[8] == 0 and p[4] > 0:
            
            heapq.heappush(ready_queue, (p[3], p[1], i)) 
            p[8] = 1 
        i += 1
    
    if current_running_index != -1 and processes[current_running_index][4] > 0:
        p = processes[current_running_index]
        heapq.heappush(ready_queue, (p[3], p[1], current_running_index))
        current_running_index = -1
        
    if ready_queue:
        priority, at, process_index = heapq.heappop(ready_queue)
        current_running_index = process_index
        p = processes[current_running_index]
        
        current_time += 1
        p[4] -= 1 
        p[8] = 1 
        
        if p[4] == 0:
            completed_count += 1
            
            p[5] = current_time
            p[6] = p[5] - p[1]
            p[7] = p[6] - p[2]
            
            total_wt += p[7]
            total_tat += p[6]
            
            results_dict[p[0]] = {'AT': p[1], 'BT': p[2], 'P': p[3], 'CT': p[5], 'TAT': p[6], 'WT': p[7]}
            current_running_index = -1
            
    else:
        earliest_arrival = float('inf')
        i = 0
        while i < NOP:
            p_check = processes[i]
            if p_check[4] > 0 and p_check[1] > current_time:
                if p_check[1] < earliest_arrival:
                    earliest_arrival = p_check[1]
            i += 1
            
        if earliest_arrival != float('inf'):
            current_time = earliest_arrival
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