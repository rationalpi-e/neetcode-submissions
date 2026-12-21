# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        dq = collections.deque([root])
        res = []

        while dq:
            rightside = None
            for i in range(len(dq)):
                node = dq.popleft()
                if node:
                    rightside = node
                    dq.append(node.left)
                    dq.append(node.right)

            if rightside:
                res.append(rightside.val)

        return res