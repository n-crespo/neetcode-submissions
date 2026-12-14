# 2 pointers solution
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        result, l, r = 0, 0, 0
        bucket1, bucket2 = [None, 0], [None, 0]
        print(bucket1, bucket2)
        while r < len(fruits):
            current_type = fruits[r]

            # add to our buckets if proper type.
            if current_type == bucket1[0]:
                bucket1[1] += 1
            elif current_type == bucket2[0]:
                bucket2[1] += 1
            elif not bucket1[1]:
                # bucket 1 is empty, put stuff there
                bucket1 = [current_type, 1]
            elif not bucket2[1]:
                # bucket 2 is empty, put stuff there
                bucket2 = [current_type, 1]
            elif bucket1 != None and bucket2 != None:
                print("buckets full...")
                # bucket types are both assigned, and neither match current type.
                # we cannot take this fruit.
                result = max(result, bucket1[1] + bucket2[1])
                print(f"new result: {result}")
                # move left until one bucket is empty
                while bucket1[1] > 0 and bucket2[1] > 0:
                    if fruits[l] == bucket1[0]:
                        print("bucket1 -1")
                        bucket1[1] -= 1
                    elif fruits[l] == bucket2[0]:
                        print("bucket2 -1")
                        bucket2[1] -= 1
                    print(bucket1, bucket2)
                    l += 1
                print(l, r)
                r -= 1
                # now one bucket is empty!
            r += 1
            print(bucket1, bucket2)
        return max(result, bucket1[1] + bucket2[1])

