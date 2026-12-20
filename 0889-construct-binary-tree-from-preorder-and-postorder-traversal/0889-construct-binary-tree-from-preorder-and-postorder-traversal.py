# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> TreeNode | None:
       
        if not preorder:
            return None

        root = TreeNode(preorder[0])

        if len(preorder) == 1:
            return root

        left_root = preorder[1]
        mid = postorder.index(left_root)

        left_size = mid + 1

        root.left = self.constructFromPrePost(
            preorder[1:left_size + 1],
            postorder[:left_size]
        )

        root.right = self.constructFromPrePost(
            preorder[left_size + 1:],
            postorder[left_size:-1]
        )

        return root 