# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            if not node:
                return 0

            goodNode = 1 if node.val >= maxVal else 0
            maxVal = max(maxVal, node.val)
            goodNode += dfs(node.left, maxVal)
            goodNode += dfs(node.right, maxVal)
            return  goodNode

        return  dfs(root, root.val)