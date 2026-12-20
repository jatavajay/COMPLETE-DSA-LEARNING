# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        que = deque([root])
        result = []

        while que:
            level = []
            size = len(que)

            for _ in range(size):
                curr = que.popleft()
                level.append(curr.val)

                if curr.left:
                    que.append(curr.left)

                if curr.right:
                    que.append(curr.right)

            result.append(level)
        return result