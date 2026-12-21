class TreeNode:
    """
    Represents a single node in a Binary Search Tree(BST)
    """
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    A Binary Search Tree (BST) maintaining the ordering invariant:
    all keys in node.left < node.key < all keys in node.right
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

    def insert(self, key) -> None:
        new_node = TreeNode(key)
        if self.root is None:
            self.root = new_node
            self._size += 1
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    self._size += 1
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    self._size += 1
                    return
                current = current.right
            else:
                # Ignoring duplicates to preserve the strict left < node < right ordering
                return

    def search(self, key):
        current = self.root
        while current is not None:
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return current
        return None

    def contains(self, key) -> bool:
        return self.search(key) is not None

    def find_min(self):
        if self.is_empty():
            raise ValueError("Cannot find minimum in an empty BST")
        return self._find_min_node(self.root).key

    def find_max(self):
        if self.is_empty():
            raise ValueError("Cannot find maximum in an empty BST")

        current = self.root
        while current.right is not None:
            current = current.right
        return current.key

    def _find_min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, key) -> None:
        self.root, deleted = self._delete_recursive(self.root, key)
        if not deleted:
            raise KeyError(f"Key not found: {key!r}")
        self._size -= 1

    def _delete_recursive(self, node, key):
        if node is None:
            return None, False

        if key < node.key:
            node.left, deleted = self._delete_recursive(node.left, key)
            return node, deleted
        if key > node.key:
            node.right, deleted = self._delete_recursive(node.right, key)
            return node, deleted

        # Case 1: Leaf node (no children)
        if node.left is None and node.right is None:
            return None, True
        # Case 2: Single child (bypass the removed node and sever its link)
        if node.left is None:
            child = node.right
            node.right = None
            return child, True
        if node.right is None:
            child = node.left
            node.left = None
            return child, True

        # Case 3: Two children (replace key with in-order successor from right subtree)
        successor = self._find_min_node(node.right)
        node.key = successor.key
        node.right, _ = self._delete_recursive(node.right, successor.key)
        return node, True