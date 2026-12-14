import heapq

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        # fruits[i] = i'th tree's type of fruit
        # 
        # rules:
        # - 2 baskets, each can hold ONE type of fruit
        # - (starting somewhere), pick ONE fruit from every tree, then next (to the right)
        # - stop once tree has fruit you can't fit in baskets


        # return max number of fruits you can pick

        # goal:
        # [0]: number of trees 

        # heapq.heapify(fruits) # O(n) sort ascending

        result = 0
        for i in range(len(fruits)):

            if i > 0 and fruits[i] == fruits[i-1]:
                # skip this, a previous case 
                # should've considered it
                continue

            bucket1 = [-1, 0] # type, count
            bucket2 = [-1, 0] # type, count
            done = False

            bucket1[0] = fruits[i] # store current type
            print(f"bucket1 type: {fruits[i]}")
            while i < len(fruits) and done == False:
                if fruits[i] == bucket1[0]:
                    bucket1[1] += 1
                else:
                    if bucket2[0] == -1: 
                        # if we haven't set a type, set it
                        bucket2[0] = fruits[i]
                        bucket2[1] += 1
                    elif fruits[i] == bucket2[0]:
                        # we have seen a type, and it matches
                        print(f"adding to bucket2({bucket2[0]}")
                        bucket2[1] += 1
                    else:
                        print("settting done")
                        done = True
                        # we have seem a type, and it doesn't match.
                i += 1
            print(f"done, {bucket1}, {bucket2}")
            result = max(result, bucket1[1] + bucket2[1])
        return result







