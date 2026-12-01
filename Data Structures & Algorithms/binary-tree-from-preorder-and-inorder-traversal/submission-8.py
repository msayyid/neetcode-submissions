# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder = node - left - right
        # inorder = left - node - right

        stack = []
        root = TreeNode(preorder[0])

        stack.append(root)
        i = 0 # pointer to track inorder 

        for val in preorder[1:]:
            node = TreeNode(val)
            
            # if stack top is not equal to the current inorder val
            # we have not finished the left side of it
            # so we just keep attaching left
            if stack[-1].val != inorder[i]:
                stack[-1].left = node
                stack.append(node)

            else:

                # now inorder[i] is equal to stack top
                # meaning: left of the current stack top is finished
                # and we need to decide whether to climb up and 
                # or go right, we may climb up several times if the left 
                # of theirs is finished as well
                while stack and stack[-1].val == inorder[i]:
                    last_popped = stack.pop()
                    i += 1
                
                # last_popped is the final node we climbed to.
                # Its left subtree is finished, and the next node
                # in preorder starts its right subtree.
                last_popped.right = node

                # The new node may have children of its own.
                stack.append(node)
        return root
