# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        under= float("-inf")
        over= float("inf")


        def isValidBSTConstraint(root: Optional[TreeNode], underLimit: int, overLimit: int) -> bool:
            valid = ( underLimit < root.val < overLimit)
            return valid and (isValidBSTConstraint(root.left, underLimit, root.val ) if root.left else True) and (isValidBSTConstraint(root.right, root.val, overLimit) if root.right else True)


        return isValidBSTConstraint(root, under, over)
        