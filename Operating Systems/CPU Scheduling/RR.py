class RR:
    def __init__(self, processes, time_quanta):
        self.processes = processes
        self.time_quanta = time_quanta
        self.sorted_processes = sorted(processes, key=lambda p: (p.at, p.pid))
        self.completion_times = []
        self.turnaround_times = []
        self.waiting_times = []
        self.gantt = []
        self.avg_tat = 0
        self.avg_wt = 0
        self.throughput = 0
    
    def run(self):
        current_time = 0
        complete = 0
        n = len(self.processes)
        ready_queue = []
        last_pros = None
        last_start = 0

        while complete < n:
            for p in self.sorted_processes:
                if p.at <= current_time and p.remaining_bt > 0 and p not in ready_queue:
                    self.gantt.append((current_time, p.pid, p.remaining_bt))
                    ready_queue.append(p)
            if not ready_queue:
                next_avalible = min([p.at for p in self.processes if p.remaining_bt > 0], default=float('inf'))
                if next_avalible != current_time:
                    self.gantt.append((current_time, "IDLE", next_avalible))
                    current_time = next_avalible
                continue

            current_process = ready_queue.pop(0)
            
            if last_pros != current_process.pid:
                if last_pros is not None:
                    self.gantt.append((last_start, last_pros, current_time))
                last_pros = current_process.pid
                last_start = current_time

            executeTime = min(self.time_quanta, current_process.remaining_bt)
            current_process.remaining_bt -= executeTime
            current_time += executeTime

            if current_process.remaining_bt == 0:
                complete += 1
                self.gantt.append((last_start, current_process.pid, current_time))
                last_pros = None
                com_time = current_time
                tat = com_time - current_process.at
                wt = tat - current_process.bt
                self.completion_times.append(com_time)
                self.turnaround_times.append(tat)
                self.waiting_times.append(wt)
            else:
                ready_queue.append(current_process)
                
        self.avg_tat = sum(self.turnaround_times) / len(self.turnaround_times)
        self.avg_wt = sum(self.waiting_times) / len(self.waiting_times)
        self.throughput = len(self.processes) / current_time

    def printrr(self):
        print("___________Round Robin___________ ")
        print("Process ID ", end = "")
        for row in self.processes:
            print(f'{row.pid} ', end ="")
        print(f'\nWaiting Time ', end = "")
        for row in self.waiting_times:
            print(f'{row} ', end ="")
        print(f'\nTurnaround Time ', end = "")
        for row in self.turnaround_times:
            print(f'{row} ', end ="")

        print("\n")

        print(f'Round Robin Gantt Chart')
        for start, pid, end in self.gantt:
            print(f'[{start}]--[{pid}]--[{end}]')
        
        print()

        print(f'Average Waiting Time: {self.avg_wt}', end="")
        print(f'\nAverage Turnaround Time: {self.avg_tat}', end="")
        print(f'\nThroughput: {self.throughput}', end="")
