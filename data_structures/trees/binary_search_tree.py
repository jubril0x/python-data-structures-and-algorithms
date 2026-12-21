class TreeNode:
    """
    Represents a single node in a Binary Search Tree.
    """
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    A Binary Search Tree (BST) maintaining the ordering invariant:
    all keys in node.left < node.key < all keys in node.right.
    """
    def __init__(self):
        self.root = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty BST"

        elements = []
        self._collect_inorder(self.root, elements)
        return "BST (in-order): " + ", ".join(str(k) for k in elements)

    def _collect_inorder(self, node, elements: list) -> None:
        if node is not None:
            self._collect_inorder(node.left, elements)
            elements.append(node.key)
            self._collect_inorder(node.right, elements)