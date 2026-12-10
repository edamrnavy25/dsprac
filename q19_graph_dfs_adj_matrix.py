"""Q19: Represent a graph using an adjacency matrix and perform Depth First Search (DFS)."""


class GraphMatrix:
    """Graph represented by an N x N adjacency matrix."""

    def __init__(self, num_vertices: int, directed: bool = False) -> None:
        if num_vertices <= 0:
            raise ValueError("Number of vertices must be positive")
        self.num_vertices = num_vertices
        self.directed = directed
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]

    def add_edge(self, u: int, v: int) -> None:
        """Add an edge between vertex u and vertex v (0-indexed)."""
        if not (0 <= u < self.num_vertices and 0 <= v < self.num_vertices):
            raise IndexError("Vertex index out of range")
        self.matrix[u][v] = 1
        if not self.directed:
            self.matrix[v][u] = 1

    def dfs(self, start: int) -> list[int]:
        """Perform recursive Depth First Search starting from vertex `start`."""
        if not (0 <= start < self.num_vertices):
            raise IndexError("Start vertex out of range")

        visited = [False] * self.num_vertices
        order: list[int] = []

        def _dfs(vertex: int) -> None:
            visited[vertex] = True
            order.append(vertex)
            for neighbor in range(self.num_vertices):
                if self.matrix[vertex][neighbor] == 1 and not visited[neighbor]:
                    _dfs(neighbor)

        _dfs(start)
        return order

    def display_matrix(self) -> None:
        """Print the adjacency matrix."""
        for row in self.matrix:
            print(" ", row)


def main() -> None:
    graph = GraphMatrix(5)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
    for u, v in edges:
        graph.add_edge(u, v)

    print("Adjacency Matrix:")
    graph.display_matrix()
    print("DFS traversal starting from vertex 0:", graph.dfs(0))


if __name__ == "__main__":
    main()
