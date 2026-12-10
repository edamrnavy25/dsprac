"""Q17: Construct a binary tree using inorder and preorder traversal sequences."""


class TreeNode:
    """Node of a binary tree."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    """Construct a binary tree from unique-value preorder and inorder sequences."""
    if len(preorder) != len(inorder):
        raise ValueError("Preorder and inorder lists must have the same length")
    if not preorder:
        return None
    if len(set(inorder)) != len(inorder):
        raise ValueError("Traversal sequences must contain unique elements")

    inorder_index = {val: idx for idx, val in enumerate(inorder)}
    pre_idx = 0

    def helper(left: int, right: int) -> TreeNode | None:
        nonlocal pre_idx
        if left > right:
            return None

        root_val = preorder[pre_idx]
        pre_idx += 1
        if root_val not in inorder_index:
            raise ValueError(f"Element {root_val} from preorder not found in inorder")

        mid = inorder_index[root_val]
        if mid < left or mid > right:
            raise ValueError("Preorder and inorder sequences do not form a valid binary tree")

        node = TreeNode(root_val)
        node.left = helper(left, mid - 1)
        node.right = helper(mid + 1, right)
        return node

    return helper(0, len(inorder) - 1)


def get_preorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return [root.data] + get_preorder(root.left) + get_preorder(root.right)


def get_inorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return get_inorder(root.left) + [root.data] + get_inorder(root.right)


def get_postorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return get_postorder(root.left) + get_postorder(root.right) + [root.data]


def main() -> None:
    preorder_seq = [3, 9, 20, 15, 7]
    inorder_seq = [9, 3, 15, 20, 7]

    root = build_tree(preorder_seq, inorder_seq)
    print("Input Preorder: ", preorder_seq)
    print("Input Inorder:  ", inorder_seq)
    print("Built Preorder: ", get_preorder(root))
    print("Built Inorder:  ", get_inorder(root))
    print("Built Postorder:", get_postorder(root))


if __name__ == "__main__":
    main()
