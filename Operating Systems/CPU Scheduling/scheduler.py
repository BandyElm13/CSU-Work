import sys
import csv
import copy
import FCFS
import SJFWP
import RR
class Process:
    def __init__(self, data):
        self.pid = int(data[0])
        self.at =  int(data[1])
        self.bt =  int(data[2])
        self.remaining_bt = self.bt
    def __str__(self):
        return f'ProcessID = {self.pid}, Arrival Time = {self.at}, Burst Time = {self.bt}'
        
def readcsv(file):
    data = []
    with open(file, 'r') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            if data[row] != 0:
                data.append(row)
    return data

def __main__():
    if len(sys.argv) != 3:
        sys.exit()
    csv = sys.argv[1]
    time_quanta = int(sys.argv[2])
    processes = []
    data = readcsv(csv)
    for row in data:
        process = Process(row)
        processes.append(process)
        
#printing the data out START\
    fcfs_processes = copy.deepcopy(processes)
    fcfs = FCFS.FCFS(fcfs_processes)
    fcfs.run()
    fcfs.printfcfs()

    print("\n")

    sjfwp_processes = copy.deepcopy(processes)
    sjfwp = SJFWP.SJFWP(sjfwp_processes)
    sjfwp.run()
    sjfwp.printSJFWP()

    print("\n")
    rr_processes = copy.deepcopy(processes)
    rr = RR.RR(rr_processes, time_quanta)
    rr.run()
    rr.printrr()

    
if __name__ == "__main__":
    __main__()