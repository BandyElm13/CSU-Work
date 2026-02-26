
class SJFWP:
    def __init__(self, processes):
        self.processes = processes
        self.queue = processes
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
        n = len(self.queue)
        last_pros = None
        last_start = 0

        while complete < n:
            availible = [p for p in self.queue if p.at <= current_time and p.remaining_bt > 0]
            if not availible:
                next_avalible = min([p.at for p in self.queue if p.remaining_bt > 0], default=float('inf'))
                if next_avalible != current_time:
                    self.gantt.append((current_time, "IDLE", next_avalible))
                    current_time = next_avalible
                continue
            current_process = min(availible, key=lambda p: (p.remaining_bt, p.pid))
            
            if last_pros != current_process.pid:
                if last_pros is not None:
                    self.gantt.append((last_start, last_pros, current_time))
                last_pros = current_process.pid
                last_start = current_time

            current_process.remaining_bt -= 1
            current_time += 1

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
        self.avg_tat = sum(self.turnaround_times) / len(self.turnaround_times)
        self.avg_wt = sum(self.waiting_times) / len(self.waiting_times)
        self.throughput = len(self.processes) / current_time


    def printSJFWP(self):
        print("___Shortest Job First with Preemption____")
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

        print(f'Shortest Job First with Preemption Gantt Chart')
        for start, pid, end in self.gantt:
            print(f'[{start}]--[{pid}]--[{end}]')
        
        print()

        print(f'Average Waiting Time: {self.avg_wt}', end="")
        print(f'\nAverage Turnaround Time: {self.avg_tat}', end="")
        print(f'\nThroughput: {self.throughput}', end="")
