"""Comprehensive unit tests for all 20 DSA Python practical solutions."""

import unittest

from q01_array_operations import delete_at, insert_at, search, traverse
from q02_linear_and_binary_search import binary_search, linear_search
from q03_bubble_sort import bubble_sort
from q04_insertion_sort import insertion_sort
from q05_singly_linked_list_create_display import SinglyLinkedList as SLLDisplay
from q06_singly_linked_list_insert import SinglyLinkedList as SLLInsert
from q07_singly_linked_list_delete import SinglyLinkedList as SLLDelete
from q08_singly_linked_list_reverse import SinglyLinkedList as SLLReverse
from q09_doubly_linked_list import DoublyLinkedList
from q10_circular_linked_list import CircularLinkedList
from q11_stack_using_list import Stack
from q12_balanced_parentheses import is_balanced
from q13_circular_queue import CircularQueue
from q14_priority_queue import PriorityQueue
from q15_binary_tree_traversals import (
    TreeNode as BTNode15,
    build_sample_tree,
    inorder,
    postorder,
    preorder,
)
from q16_binary_tree_level_order import TreeNode as BTNode16, level_order
from q17_construct_binary_tree import build_tree, get_inorder, get_postorder, get_preorder
from q18_avl_tree import AVLNode, AVLTree
from q19_graph_dfs_adj_matrix import GraphMatrix
from q20_graph_bfs_adj_list import GraphList


class TestDSAPracticals(unittest.TestCase):
    def test_q01_array_operations(self) -> None:
        arr = [10, 20, 30]
        insert_at(arr, 1, 15)
        self.assertEqual(traverse(arr), [10, 15, 20, 30])
        self.assertEqual(delete_at(arr, 2), 20)
        self.assertEqual(arr, [10, 15, 30])
        self.assertEqual(search(arr, 15), 1)
        self.assertEqual(search(arr, 99), -1)
        with self.assertRaises(IndexError):
            insert_at(arr, 10, 5)
        with self.assertRaises(IndexError):
            delete_at(arr, 3)

    def test_q02_searches(self) -> None:
        data = [2, 5, 8, 12, 16, 23, 38]
        self.assertEqual(linear_search(data, 16)[0], 4)
        self.assertEqual(binary_search(data, 16)[0], 4)
        self.assertEqual(linear_search(data, 99)[0], -1)
        self.assertEqual(binary_search(data, 99)[0], -1)
        self.assertEqual(binary_search([], 1), (-1, 0))

    def test_q03_bubble_sort(self) -> None:
        self.assertEqual(bubble_sort([5, 1, 4, 2, 8], verbose=False), [1, 2, 4, 5, 8])
        self.assertEqual(bubble_sort([], verbose=False), [])
        self.assertEqual(bubble_sort([1], verbose=False), [1])

    def test_q04_insertion_sort(self) -> None:
        self.assertEqual(insertion_sort([12, 11, 13, 5, 6]), [5, 6, 11, 12, 13])
        self.assertEqual(insertion_sort([]), [])
        self.assertEqual(insertion_sort([3, 3, 1]), [1, 3, 3])

    def test_q05_sll_create_display(self) -> None:
        sll = SLLDisplay([1, 2, 3])
        self.assertEqual(sll.to_list(), [1, 2, 3])
        self.assertEqual(sll.display(), "1 -> 2 -> 3 -> None")
        self.assertEqual(SLLDisplay().display(), "Empty List")

    def test_q06_sll_insert(self) -> None:
        sll = SLLInsert()
        sll.insert_at_beginning(20)
        sll.insert_at_end(40)
        sll.insert_at_position(10, 1)
        sll.insert_at_position(30, 3)
        sll.insert_at_position(50, 5)
        self.assertEqual(sll.to_list(), [10, 20, 30, 40, 50])
        with self.assertRaises(IndexError):
            sll.insert_at_position(99, 0)
        with self.assertRaises(IndexError):
            sll.insert_at_position(99, 7)

    def test_q07_sll_delete(self) -> None:
        sll = SLLDelete([10, 20, 30, 40, 50])
        self.assertEqual(sll.delete_from_beginning(), 10)
        self.assertEqual(sll.delete_from_end(), 50)
        self.assertEqual(sll.delete_at_position(2), 30)
        self.assertEqual(sll.to_list(), [20, 40])
        self.assertEqual(sll.delete_from_end(), 40)
        self.assertEqual(sll.delete_from_end(), 20)
        self.assertEqual(sll.to_list(), [])
        with self.assertRaises(IndexError):
            sll.delete_from_beginning()
        with self.assertRaises(IndexError):
            sll.delete_from_end()

    def test_q08_sll_reverse(self) -> None:
        sll = SLLReverse([1, 2, 3, 4])
        sll.reverse()
        self.assertEqual(sll.to_list(), [4, 3, 2, 1])
        empty = SLLReverse()
        empty.reverse()
        self.assertEqual(empty.to_list(), [])

    def test_q09_doubly_linked_list(self) -> None:
        dll = DoublyLinkedList([10, 20, 30])
        self.assertEqual(dll.traverse_forward(), [10, 20, 30])
        self.assertEqual(dll.traverse_backward(), [30, 20, 10])
        empty = DoublyLinkedList()
        self.assertEqual(empty.traverse_forward(), [])
        self.assertEqual(empty.traverse_backward(), [])

    def test_q10_circular_linked_list(self) -> None:
        cll = CircularLinkedList()
        cll.insert_at_beginning(20)
        cll.insert_at_beginning(10)
        cll.insert_at_end(30)
        self.assertEqual(cll.to_list(), [10, 20, 30])
        self.assertEqual(cll.delete_from_beginning(), 10)
        self.assertEqual(cll.delete_from_end(), 30)
        self.assertTrue(cll.delete_value(20))
        self.assertFalse(cll.delete_value(20))
        self.assertEqual(cll.to_list(), [])

    def test_q11_stack(self) -> None:
        st = Stack()
        self.assertTrue(st.is_empty())
        st.push(5)
        st.push(10)
        self.assertEqual(st.peek(), 10)
        self.assertEqual(st.display(), [5, 10])
        self.assertEqual(st.pop(), 10)
        self.assertEqual(st.pop(), 5)
        with self.assertRaises(IndexError):
            st.pop()
        with self.assertRaises(IndexError):
            st.peek()

    def test_q12_balanced_parentheses(self) -> None:
        self.assertTrue(is_balanced(""))
        self.assertTrue(is_balanced("{[a + b] * (c - d)}"))
        self.assertFalse(is_balanced("([)]"))
        self.assertFalse(is_balanced("((()"))
        self.assertFalse(is_balanced(")("))

    def test_q13_circular_queue(self) -> None:
        cq = CircularQueue(3)
        self.assertTrue(cq.is_empty())
        cq.enqueue(1)
        cq.enqueue(2)
        cq.enqueue(3)
        self.assertTrue(cq.is_full())
        with self.assertRaises(OverflowError):
            cq.enqueue(4)
        self.assertEqual(cq.dequeue(), 1)
        cq.enqueue(4)
        self.assertEqual(cq.display(), [2, 3, 4])
        self.assertEqual(cq.dequeue(), 2)
        self.assertEqual(cq.dequeue(), 3)
        self.assertEqual(cq.dequeue(), 4)
        self.assertTrue(cq.is_empty())
        with self.assertRaises(IndexError):
            cq.dequeue()

    def test_q14_priority_queue(self) -> None:
        pq = PriorityQueue()
        pq.insert("low", 5)
        pq.insert("high1", 1)
        pq.insert("high2", 1)
        pq.insert("mid", 3)
        self.assertEqual(pq.delete(), (1, "high1"))
        self.assertEqual(pq.delete(), (1, "high2"))
        self.assertEqual(pq.delete(), (3, "mid"))
        self.assertEqual(pq.delete(), (5, "low"))
        with self.assertRaises(IndexError):
            pq.delete()

    def test_q15_binary_tree_traversals(self) -> None:
        root = build_sample_tree()
        self.assertEqual(preorder(root), [1, 2, 4, 5, 3, 6])
        self.assertEqual(inorder(root), [4, 2, 5, 1, 3, 6])
        self.assertEqual(postorder(root), [4, 5, 2, 6, 3, 1])
        self.assertEqual(inorder(BTNode15(42)), [42])
        self.assertEqual(inorder(None), [])

    def test_q16_level_order(self) -> None:
        root = BTNode16(1)
        root.left = BTNode16(2)
        root.right = BTNode16(3)
        root.left.left = BTNode16(4)
        root.right.right = BTNode16(5)
        self.assertEqual(level_order(root), [1, 2, 3, 4, 5])
        self.assertEqual(level_order(None), [])

    def test_q17_construct_binary_tree(self) -> None:
        pre = [3, 9, 20, 15, 7]
        ino = [9, 3, 15, 20, 7]
        root = build_tree(pre, ino)
        self.assertEqual(get_preorder(root), pre)
        self.assertEqual(get_inorder(root), ino)
        self.assertEqual(get_postorder(root), [9, 15, 7, 20, 3])
        self.assertIsNone(build_tree([], []))
        with self.assertRaises(ValueError):
            build_tree([1, 2], [1])
        with self.assertRaises(ValueError):
            build_tree([1, 2, 3, 4], [4, 3, 1, 2])  # invalid pair for tree

    def _assert_avl_valid(self, node: AVLNode | None) -> int:
        if node is None:
            return 0
        lh = self._assert_avl_valid(node.left)
        rh = self._assert_avl_valid(node.right)
        self.assertLessEqual(abs(lh - rh), 1)
        if node.left is not None:
            self.assertLess(node.left.key, node.key)
        if node.right is not None:
            self.assertGreater(node.right.key, node.key)
        self.assertEqual(node.height, 1 + max(lh, rh))
        return node.height

    def test_q18_avl_tree_all_rotations(self) -> None:
        # LL rotation
        ll = AVLTree()
        for k in [30, 20, 10]:
            ll.insert(k)
        self._assert_avl_valid(ll.root)
        self.assertEqual(ll.preorder(), [20, 10, 30])

        # RR rotation
        rr = AVLTree()
        for k in [10, 20, 30]:
            rr.insert(k)
        self._assert_avl_valid(rr.root)
        self.assertEqual(rr.preorder(), [20, 10, 30])

        # LR rotation
        lr = AVLTree()
        for k in [30, 10, 20]:
            lr.insert(k)
        self._assert_avl_valid(lr.root)
        self.assertEqual(lr.preorder(), [20, 10, 30])

        # RL rotation
        rl = AVLTree()
        for k in [10, 30, 20]:
            rl.insert(k)
        self._assert_avl_valid(rl.root)
        self.assertEqual(rl.preorder(), [20, 10, 30])

        # Combined sequence
        avl = AVLTree()
        for k in [10, 20, 30, 40, 50, 25]:
            avl.insert(k)
        self._assert_avl_valid(avl.root)
        self.assertEqual(avl.inorder(), [10, 20, 25, 30, 40, 50])

    def test_q19_graph_dfs_matrix(self) -> None:
        g = GraphMatrix(5)
        for u, v in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]:
            g.add_edge(u, v)
        self.assertEqual(g.dfs(0), [0, 1, 3, 4, 2])
        with self.assertRaises(IndexError):
            g.dfs(5)

    def test_q20_graph_bfs_list(self) -> None:
        g = GraphList()
        for u, v in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]:
            g.add_edge(u, v)
        self.assertEqual(g.bfs(0), [0, 1, 2, 3, 4])
        with self.assertRaises(KeyError):
            g.bfs(99)


if __name__ == "__main__":
    unittest.main()
