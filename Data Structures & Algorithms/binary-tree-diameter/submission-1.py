# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        stack = [root]
        # important: base case in map is 0, 0
        # if child doesn't exist, we consider it processed
        mp = {None: (0, 0)}


        while stack:
            # get last visited node
            node = stack[-1]

            # go all the way down left path
            if node.left and node.left not in mp:
                stack.append(node.left)
            # go all the way down right path if can't do left
            elif node.right and node.right not in mp:
                stack.append(node.right)
            else:
                # every child has been fully processed
                node = stack.pop()

                leftHeight, leftDiameter = mp[node.left]
                rightHeight, rightDiameter = mp[node.right]

                mp[node] = (1 + max(leftHeight, rightHeight),
                           max(leftHeight + rightHeight, leftDiameter, rightDiameter))

        return mp[root][1] # diameter
