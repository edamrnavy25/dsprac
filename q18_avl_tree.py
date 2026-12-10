"""Q18: Insert nodes into an AVL tree and perform the required rotations."""


class AVLNode:
    """Node of an AVL self-balancing binary search tree."""

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: AVLNode | None = None
        self.right: AVLNode | None = None
        self.height = 1


class AVLTree:
    """AVL tree supporting insertion with LL, RR, LR, and RL rotations."""

    def __init__(self) -> None:
        self.root: AVLNode | None = None

    @staticmethod
    def _height(node: AVLNode | None) -> int:
        return node.height if node is not None else 0

    def _balance_factor(self, node: AVLNode | None) -> int:
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _update_height(self, node: AVLNode) -> None:
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        x = y.left
        assert x is not None
        t2 = x.right

        x.right = y
        y.left = t2

        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        y = x.right
        assert y is not None
        t2 = y.left

        y.left = x
        x.right = t2

        self._update_height(x)
        self._update_height(y)
        return y

    def insert(self, key: int, verbose: bool = False) -> None:
        """Insert key into the AVL tree and rebalance."""
        self.root = self._insert(self.root, key, verbose)

    def _insert(self, node: AVLNode | None, key: int, verbose: bool) -> AVLNode:
        if node is None:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key, verbose)
        elif key > node.key:
            node.right = self._insert(node.right, key, verbose)
        else:
            return node  # Duplicate keys are ignored

        self._update_height(node)
        balance = self._balance_factor(node)

        # Left-Left (LL) case
        if balance > 1 and node.left is not None and key < node.left.key:
            if verbose:
                print(f"  [Rotation] LL (Right Rotate) at node {node.key}")
            return self._rotate_right(node)

        # Right-Right (RR) case
        if balance < -1 and node.right is not None and key > node.right.key:
            if verbose:
                print(f"  [Rotation] RR (Left Rotate) at node {node.key}")
            return self._rotate_left(node)

        # Left-Right (LR) case
        if balance > 1 and node.left is not None and key > node.left.key:
            if verbose:
                print(f"  [Rotation] LR (Left-Right Rotate) at node {node.key}")
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right-Left (RL) case
        if balance < -1 and node.right is not None and key < node.right.key:
            if verbose:
                print(f"  [Rotation] RL (Right-Left Rotate) at node {node.key}")
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def inorder(self) -> list[int]:
        """Return keys in sorted (inorder) sequence."""
        result: list[int] = []

        def _walk(node: AVLNode | None) -> None:
            if node is None:
                return
            _walk(node.left)
            result.append(node.key)
            _walk(node.right)

        _walk(self.root)
        return result

    def preorder(self) -> list[int]:
        """Return keys in preorder sequence (useful for seeing tree structure)."""
        result: list[int] = []

        def _walk(node: AVLNode | None) -> None:
            if node is None:
                return
            result.append(node.key)
            _walk(node.left)
            _walk(node.right)

        _walk(self.root)
        return result


def main() -> None:
    avl = AVLTree()
    keys = [10, 20, 30, 40, 50, 25]
    for key in keys:
        print(f"Inserting {key}:")
        avl.insert(key, verbose=True)

    print("AVL Inorder (sorted): ", avl.inorder())
    print("AVL Preorder (root first):", avl.preorder())


if __name__ == "__main__":
    main()
