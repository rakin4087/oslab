def read_processes_from_file(filename):
    processes = []
    with open(filename, 'r') as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) != 2:
                continue
            pid, burst_time = parts
            processes.append((pid, int(burst_time)))
    return processes

def fcfs_scheduling(processes):
    completion_time = []
    turnaround_time = []
    waiting_time = []
    gantt_chart = []

    current_time = 0
    for pid, burst in processes:
        start_time = current_time
        current_time += burst
        end_time = current_time

        # Record times
        ct = end_time
        tat = ct  # Arrival time is assumed 0
        wt = tat - burst

        completion_time.append(ct)
        turnaround_time.append(tat)
        waiting_time.append(wt)
        gantt_chart.append((pid, start_time, end_time))

    # Print table
    print(f"{'PID':<10}{'BT':<10}{'CT':<10}{'TAT':<10}{'WT':<10}")
    for i, (pid, bt) in enumerate(processes):
        print(f"{pid:<10}{bt:<10}{completion_time[i]:<10}{turnaround_time[i]:<10}{waiting_time[i]:<10}")

    avg_tat = sum(turnaround_time) / len(processes)
    avg_wt = sum(waiting_time) / len(processes)

    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

    # Print Gantt Chart
    print("\nGantt Chart:")
    print(" " + " ".join(f"|  {pid}  " for pid, _, _ in gantt_chart) + "|")

    # Time markers
    print(" 0", end="")
    for _, start, end in gantt_chart:
        print(" "+ (" " * (7 - len(str(end)))) + str(end), end="")
    print()

# Usage
processes = read_processes_from_file('input.txt')
fcfs_scheduling(processes)
