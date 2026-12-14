# 2 pointers solution?
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res, l = 0, 0
        count = defaultdict(int)
        for r in range(len(fruits)):
            # add to our buckets if proper type.
            count[fruits[r]] += 1

            while len(count) > 2:
                ltype = fruits[l]
                count[ltype] -= 1
                l += 1
                if not count[ltype]:
                    count.pop(ltype)
            res = max(res, r - l + 1)
        return res