#MAXIMUM COST MINIMUM NUMBER OF INCENTIVES
graph={
    'CS':{'ITC':65,'PF':68,'XC':67},
    'ITC':{'PF':55,'OOP':35,'DSA':75},
    'PF':{'LA':29,'DS':21},
    'XC':{'DS':22,'TOA':36},
    'OOP':{'CCN':29,'DSA':35},
    'DSA':{'CCN':25,'DAA':35,'LA':32},
    'LA':{'DAA':35},
    'DS':{'DB':27,'TOA':32},
    'DAA':{'AI':32},
    'DB':{'AI':35,'WEB':66},
    'TOA':{'DB':35,'WEB':62,'MAD':39},
    'CCN':{'ML':55,'FYP':50,'AI':38},
    'AI':{'FYP':85},
    'WEB':{'AI':22,'FYP':41},
    'MAD':{'FYP':22},
    'ML':{'FYP':35},
    'FYP':{}
}
H={
    'CS':26,
    'ITC':22,
    'PF':21,
    'OOP':19,
    'DSA':20,
    'XC':23,
    'CCN':15,
    'ML':12,
    'AI':9,
    'LA':18,
    'DAA':14,
    'DS':16,
    'DB':14,
    'TOA':15,
    'WEB':10,
    'MAD':13,
    'FYP':0
}
def Astar(start,goal):
    cost=0
    path=[start]
    visited=[]
    queue=[cost,path]
    while queue:
        index=0
        minIndex=0
        while index<len(queue):
            current=H[queue[minIndex+1][len(queue[minIndex+1])-1]]-queue[minIndex]
            next=H[queue[index+1][len(queue[index+1])-1]]-queue[index]
            if current>next:
                minIndex=index
            index=index+2
            
        cost=queue.pop(minIndex)
        path=queue.pop(minIndex)
        last=path[-1]
        
        if last not in visited:
            visited.append(last)
        if last in goal:
            path.append(str(cost))
            return path
        
        for child in graph[last].keys():
            newPath=list(path)
            newPath.append(child)
            queue.append(cost+graph[last][child])
            queue.append(newPath)
            
print(Astar('CS',['ML','FYP','CCN','MAD']))