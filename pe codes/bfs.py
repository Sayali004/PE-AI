graph = {
  'A': ['B', 'C'],
  'B': ['D', 'E'],
  'C': ['F'],
  'D': [],
  'E': [],
  'F': []
}

def bfs(start):
  queue = [start]
  while queue:
    node = queue.pop(0)
    print(node)
    queue.extend(graph[node])

bfs('A')
