from CustomQueue_Array import CustomQueue
from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0

        q = CustomQueue()
        q.enqueue(root)
        maxD = 0

        while not q.is_empty():
            for i in range(q.size()):
                node = q.dequeue()
                if node.left:
                    q.enqueue(node.left)
                if node.right:
                    q.enqueue(node.right)
            maxD += 1

        return maxD 
    
# Test cases
if __name__ == "__main__":
    sol = Solution()

    # Test 1: empty tree
    print(sol.maxDepth(None))   # 0

    # Test 2: one node
    root1 = TreeNode(1)
    print(sol.maxDepth(root1))  # 1

    # Test 3: [3,9,20,None,None,15,7]
    root2 = TreeNode(3)
    root2.left = TreeNode(9)
    root2.right = TreeNode(20)
    root2.right.left = TreeNode(15)
    root2.right.right = TreeNode(7)
    print(sol.maxDepth(root2))  # 3

    # Test 4: skewed tree
    root3 = TreeNode(1)
    root3.left = TreeNode(2)
    root3.left.left = TreeNode(3)
    root3.left.left.left = TreeNode(4)
    print(sol.maxDepth(root3))  # 4