# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # dfs
        stack = []
        cur = root
        # we need postorder traversal, because we need 
        # the heights of the current node
        # and our diamater would be the sum of the children's heights
        heights = {root: 1}
        diameter = 0
        last_visited = None
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            
            # check if we have actually reached the actual bottom of the tree
            if stack[-1].right and stack[-1].right != last_visited:
                cur = stack[-1].right
                # last_visited = stack[-1].right
            else:

                # now we have the reached the left most child of a tree
                last_visited = stack.pop()

                if last_visited.left:
                    left_height = heights[last_visited.left]
                else:
                    left_height = 0
                
                if last_visited.right:
                    right_height = heights[last_visited.right]
                else:
                    right_height = 0

                diameter = max(diameter, left_height + right_height)
                heights[last_visited] = max(left_height, right_height) + 1
        return diameter
            
            
                