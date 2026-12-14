# 2 pointers solution optimized a bit
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res, l = 0, 0
        count = defaultdict(int)
        for r in range(len(fruits)):
            # add to our buckets if proper type.
            count[fruits[r]] += 1

            if len(count) > 2:
                count[fruits[l]] -= 1
                if not count[fruits[l]]:
                    count.pop(fruits[l])
                l += 1
        return len(fruits) - l