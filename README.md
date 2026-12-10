# Python Data Structures & Algorithms Practical Solutions

All 20 practical programs are standalone, runnable with `python <filename>.py`, and verified with `python -m unittest test_all.py`.

| Q# | Topic | File | Key Idea / Time Complexity |
|----|-------|------|-----------------------------|
| 1 | Array Operations | `q01_array_operations.py` | Insert $O(n)$, Delete $O(n)$, Search $O(n)$, Traverse $O(n)$ |
| 2 | Linear & Binary Search | `q02_linear_and_binary_search.py` | Linear $O(n)$ vs Binary $O(\log n)$ on sorted list |
| 3 | Bubble Sort | `q03_bubble_sort.py` | Adjacent swaps, prints each pass, $O(n^2)$ |
| 4 | Insertion Sort | `q04_insertion_sort.py` | Shift larger elements right, $O(n^2)$ worst / $O(n)$ best |
| 5 | Singly Linked List (Create & Display) | `q05_singly_linked_list_create_display.py` | `Node(data, next)` traversal |
| 6 | Singly Linked List (Insert) | `q06_singly_linked_list_insert.py` | Insert at head $O(1)$, end/pos $O(n)$ |
| 7 | Singly Linked List (Delete) | `q07_singly_linked_list_delete.py` | Delete head $O(1)$, end/pos $O(n)$ |
| 8 | Reverse Singly Linked List | `q08_singly_linked_list_reverse.py` | Three pointers (`prev`, `curr`, `nxt`), $O(n)$ time, $O(1)$ space |
| 9 | Doubly Linked List | `q09_doubly_linked_list.py` | `prev` & `next` pointers; forward and backward traversal |
| 10 | Circular Linked List | `q10_circular_linked_list.py` | `tail.next` points to `head`; insert & delete |
| 11 | Stack Using List | `q11_stack_using_list.py` | LIFO with `append`, `pop`, `[-1]` peek |
| 12 | Balanced Parentheses | `q12_balanced_parentheses.py` | Stack matches `()`, `[]`, `{}` in $O(n)$ |
| 13 | Circular Queue | `q13_circular_queue.py` | Fixed array with `(idx + 1) % capacity` |
| 14 | Priority Queue | `q14_priority_queue.py` | Min-heap (`heapq`) with FIFO tie-breaker |
| 15 | Binary Tree Traversals | `q15_binary_tree_traversals.py` | Recursive Preorder, Inorder, Postorder |
| 16 | Level-Order Traversal | `q16_binary_tree_level_order.py` | Queue (`deque`) BFS level-by-level |
| 17 | Construct Tree (Inorder + Preorder) | `q17_construct_binary_tree.py` | Preorder picks root; inorder splits left/right |
| 18 | AVL Tree Insert & Rotations | `q18_avl_tree.py` | Balance factor $\in \{-1, 0, 1\}$ via LL, RR, LR, RL |
| 19 | Graph DFS (Adjacency Matrix) | `q19_graph_dfs_adj_matrix.py` | `N x N` matrix + recursive DFS with `visited` |
| 20 | Graph BFS (Adjacency List) | `q20_graph_bfs_adj_list.py` | Adjacency `dict` + `deque` BFS with `visited` |
