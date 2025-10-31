graph = {
  'A': ['B', 'C'],
  'B': ['D', 'E'],
  'C': ['F'],
  'D': [],
  'E': [],
  'F': []
}

def dfs(node):
  print(node)
  for n in graph[node]:
    dfs(n)

dfs('A')
