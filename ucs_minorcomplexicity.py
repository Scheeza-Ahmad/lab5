# #if more then one goal
# graph = {
#     'S': {'A': 3, 'C': 2, 'D': 2},
#     'A': {},
#     'C': {'F': 1},
#     'D': {'B': 3, 'G': 8},
#     'B': {'E': 2},
#     'E': {'G': 2},
#     'F': {'E': 0, 'G': 4},
#     'G': {}
# }

# def ucs(start,goal):
#     #kya kya nikalna hai
#     cost=0
#     path=[start]
#     visited=[]
#     queue=[cost,path]
#     #main loop lagana hai
#     while queue:
#         #minimum index nikalna hai
#         index=0
#         minIndex=0
#         while index<len(queue):
#             if queue[index]<queue[minIndex]:
#                 minIndex=index
#             index=index+2
            
#         #cost,path aur last ki value laina
#         cost=queue.pop(minIndex)
#         path=queue.pop(minIndex)
#         last=path[-1]
        
#         #check if last is not in visited
#         if last not in visited:
#             visited.append(last)
            
#         #check if last is a goal
#         if last in goal:#agar multiple goals hain to sirf yeh line change hogi
#             path.append(str(cost))
#             return path
        
#         #ab new path ko add karna hai 
#         for child in graph[last].keys():
#             newPath=list(path)
#             newPath.append(child)
#             queue.append(cost+graph[last][child])
#             queue.append(newPath)
                   
# print(ucs('S',['E','G']))

# #if G is successor
# graph = {
#     'S': {'A': 3, 'C': 2, 'D': 2},
#     'A': {},
#     'C': {'F': 1},
#     'D': {'B': 3, 'G': 8},
#     'B': {'E': 2},
#     'E': {'G': 2},
#     'F': {'E': 0, 'G': 4},
#     'G': {}
# }
# def UCS(start,goal):
#     cost=0
#     path=["S"]
#     visited=[]
#     queue=[cost,path]
#     while queue:
#         index=0
#         minIndex=0
#         while index<len(queue):
#             if queue[minIndex]>queue[index]:
#                 minIndex=index
#             index=index+2
            
#         cost=queue.pop(minIndex)
#         path=queue.pop(minIndex)
#         last=path[-1]
        
#         if last not in visited:
#             visited.append(last)
        
#         for child in graph[last].keys():
#            #sirf yeh part different hoga 
#             if child==goal:
#                 newPath=list(path)
#                 newPath.append(child)
#                 newPath.append(str(cost+graph[last][child]))
#                 return newPath
            
#             #pichli ki tarah same
#             newPath=list(path)
#             newPath.append(child)
#             queue.append(cost+graph[last][child])
#             queue.append(newPath)
            
# print(UCS('S','G'))
            

# #ik ziyada successor hoon
# graph = {
#     'S': {'A': 3, 'C': 2, 'D': 2},
#     'A': {},
#     'C': {'F': 1},
#     'D': {'B': 3, 'G': 8},
#     'B': {'E': 2},
#     'E': {'G': 2},
#     'F': {'E': 0, 'G': 4},
#     'G': {}
# }
# def UCS(start,goal):
#     cost=0
#     path=["S"]
#     visited=[]
#     queue=[cost,path]
#     while queue:
#         index=0
#         minIndex=0
#         while index<len(queue):
#             if queue[minIndex]>queue[index]:
#                 minIndex=index
#             index=index+2
            
#         cost=queue.pop(minIndex)
#         path=queue.pop(minIndex)
#         last=path[-1]
        
#         if last not in visited:
#             visited.append(last)
        
#         for child in graph[last].keys():
#            #sirf yeh part different hoga 
#             if child in goal:
#                 newPath=list(path)
#                 newPath.append(child)
#                 newPath.append(str(cost+graph[last][child]))
#                 return newPath 
            
#             #pichli ki tarah same
#             newPath=list(path)
#             newPath.append(child)
#             queue.append(cost+graph[last][child])
#             queue.append(newPath)            
# print(UCS('S',['E','G']))