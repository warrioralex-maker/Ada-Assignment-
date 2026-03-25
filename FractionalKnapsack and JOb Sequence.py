def fractional_knapsack(capacity,items):
    items.sort(key=lambda x: x[1]/x[0], reverse=True)
    total_value = 0
    
    for weight, value in items:
        if capacity >= weight:
            capacity -= weight
            total_value += value
        else:
            total_value += value * (capacity / weight)
            break
    return total_value 



def jobScheduling(jobs):
    jobs.sort(key=lambda x: x[1])
    c=1
    end=jobs[0][1]
    for i in range(1,len(jobs)):
        if jobs[i][0]>=end:
            c+=1
            end=jobs[i][1]
    return c
