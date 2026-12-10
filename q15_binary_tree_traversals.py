"""Q15: Create a binary tree and display its preorder, inorder, and postorder traversals."""


class TreeNode:
    """Node of a binary tree."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


def preorder(root: TreeNode | None) -> list[int]:
    """Root -> Left -> Right."""
    if root is None:
        return []
    return [root.data] + preorder(root.left) + preorder(root.right)


def inorder(root: TreeNode | None) -> list[int]:
    """Left -> Root -> Right."""
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)


def postorder(root: TreeNode | None) -> list[int]:
    """Left -> Right -> Root."""
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.data]


def build_sample_tree() -> TreeNode:
    r"""Create a sample binary tree:
            1
           / \
          2   3
         / \   \
        4   5   6
    """
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.right = TreeNode(6)
    return root


def main() -> None:
    root = build_sample_tree()
    print("Preorder traversal: ", preorder(root))
    print("Inorder traversal:  ", inorder(root))
    print("Postorder traversal:", postorder(root))


if __name__ == "__main__":
    main()
