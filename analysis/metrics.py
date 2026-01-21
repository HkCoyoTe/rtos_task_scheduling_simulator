def cpu_utilization(total_time, idle_time):
    return ((total_time - idle_time) / total_time) * 100
