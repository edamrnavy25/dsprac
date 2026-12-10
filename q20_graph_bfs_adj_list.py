"""Q20: Represent a graph using an adjacency list and perform Breadth First Search (BFS)."""

from collections import deque


class GraphList:
    """Graph represented by an adjacency list."""

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self.adj: dict[int, list[int]] = {}

    def add_vertex(self, vertex: int) -> None:
        """Ensure a vertex exists in the adjacency list."""
        if vertex not in self.adj:
            self.adj[vertex] = []

    def add_edge(self, u: int, v: int) -> None:
        """Add an edge between vertex u and vertex v."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def bfs(self, start: int) -> list[int]:
        """Perform Breadth First Search starting from `start`."""
        if start not in self.adj:
            raise KeyError(f"Start vertex {start} not in graph")

        visited: set[int] = {start}
        queue: deque[int] = deque([start])
        order: list[int] = []

        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbor in self.adj[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    def display(self) -> None:
        """Print the adjacency list."""
        for vertex, neighbors in self.adj.items():
            print(f"  {vertex}: {neighbors}")


def main() -> None:
    graph = GraphList()
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
    for u, v in edges:
        graph.add_edge(u, v)

    print("Adjacency List:")
    graph.display()
    print("BFS traversal starting from vertex 0:", graph.bfs(0))


if __name__ == "__main__":
    main()
