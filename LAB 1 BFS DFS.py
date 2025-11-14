import streamlit as st
from IPython.display import Image
Image("LabReport_BSD2513_#1.jpg")
graph = {
    'A' : ['B', 'D'],
    'B' : ['C', 'E', 'G'],
    'C' : ['A'],
    'D' : ['C'],
    'E' : ['H'],
    'H' : ['F', 'G'],
    'G' : ['F'],
    'F' : []
}

visited = []
queue = []

def bfs(visited, graph, node):
    visited.append(node)
    queue.append(node)

    while queue:
        s = queue.pop(0)
        print(s, end=" ")

        for neighbour in graph[s]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)


print("BFS Traversal:")
bfs(visited, graph, 'A')

visited = []

def dfs(visited, graph, node):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)

        for neighbour in graph[node]:
            dfs(visited, graph, neighbour)


print("\nDFS Traversal:")
dfs(visited, graph, 'A')
