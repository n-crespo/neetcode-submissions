# 2 pointers solution?
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        result, l, r = 0, 0, 0
        bucket1, bucket2 = [None, 0], [None, 0]
        while r < len(fruits):
            current = fruits[r]

            # add to our buckets if proper type.
            if current == bucket1[0]:
                bucket1[1] += 1
            elif current == bucket2[0]:
                bucket2[1] += 1
            elif not bucket1[1]:
                # bucket 1 is empty, put stuff there
                bucket1 = [current, 1]
            elif not bucket2[1]:
                # bucket 2 is empty, put stuff there
                bucket2 = [current, 1]
            elif bucket1[0] != None and bucket2[0] != None:
                # bucket types are both assigned, and neither match current type.
                # we cannot take this fruit.
                result = max(result, bucket1[1] + bucket2[1])
                # move left until one bucket is empty
                while bucket1[1] > 0 and bucket2[1] > 0:
                    if fruits[l] == bucket1[0]:
                        bucket1[1] -= 1
                    elif fruits[l] == bucket2[0]:
                        bucket2[1] -= 1
                    l += 1
                r -= 1
                # now one bucket is empty!
            r += 1
        return max(result, bucket1[1] + bucket2[1])

