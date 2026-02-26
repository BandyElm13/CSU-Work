class FCFS:
    def __init__(self, processes):
        self.processes = processes
        self.sorted_process = sorted(processes, key=lambda p: (p.at, p.pid))
        self.completion_times = []
        self.turnaround_times = []
        self.waiting_times = []
        self.gantt = []
        self.avg_tat = 0
        self.avg_wt = 0
        self.throughput = 0


    def run(self):
        current_time = 0
        for process in self.sorted_process:
            start_time = max(process.at, current_time)
            if start_time > current_time:
                self.gantt.append((current_time, "IDLE", start_time))
                current_time = start_time

            end_time = start_time + process.bt
            self.gantt.append((start_time, process.pid, end_time))
            com_time = end_time
            tat = com_time - process.at
            wt = tat - process.bt

            self.completion_times.append(com_time)
            self.turnaround_times.append(tat)
            self.waiting_times.append(wt)
            current_time = end_time

        self.avg_tat = sum(self.turnaround_times) / len(self.turnaround_times)
        self.avg_wt = sum(self.waiting_times) / len(self.waiting_times)
        self.throughput = len(self.processes) / current_time

    def printfcfs(self):
        print("_______________FCFS_______________")


        print("Process ID ", end = "")
        for process in self.processes:
            print(process.pid, end = " ")


        print("\nWaiting Time ", end = "")
        for wt in self.waiting_times:
            print(f'{wt} ', end = "")



            
        print("\nTurnaround Time ", end = "")
        for tat in self.turnaround_times:
            print(f'{tat} ', end = "")
        print("\n")


        print(f'FCFS Gantt Chart\n')
        for start, pid, end in self.gantt:
            print(f'[{start}]--[{pid}]--[{end}]')


        print()


        print(f'Average Waiting Time: {self.avg_wt}')
        print(f'\nAverage Turnaround Time: {self.avg_tat}')
        print(f'\nThroughput: {self.throughput}')
