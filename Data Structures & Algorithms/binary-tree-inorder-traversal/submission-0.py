# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res: list[int] = []

        def dfs(node: TreeNode | None) -> None:
            if not node:
                return
            dfs(node.left)        # Left
            res.append(node.val)  # Root
            dfs(node.right)       # Right

        dfs(root)
        return res