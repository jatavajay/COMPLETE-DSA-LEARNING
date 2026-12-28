# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        temp = root
        while temp and temp.val != val:
            if temp.val<val:
                temp = temp.right
            else:
                temp = temp.left
        if not temp:
            return None
        # path = []
        # qu = [temp]
        # while qu:
        #     # level = qu.size()
        #     for node in qu:
        #         if node.left:
        #             path.append(node.left.val)
        #             qu.append(node.left)
        #         if node.right:
        #             path.append(node.right.val)
        #             qu.append(node.right)
        #     qu.pop(0)
        return temp

