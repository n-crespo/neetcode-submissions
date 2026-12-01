class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # substring hashmaps
        seen = {}
        target = {}

        # initialize both hashmaps to zeros
        for c in "abcdefghijklmnopqrstuvwxyz":
            target[c] = 0
            seen[c] = 0
            
        # target hashmap contains counts of target str chars
        for c in s1:
            target[c] += 1

        # first pass over initial window
        l, r = 0, len(s1)
        for i in range(l, r):
            seen[s2[i]] += 1
            print(f"adding 1 to {s2[i]}")

        # initial check for matches
        matches = 0
        for c in seen.keys():
            if seen[c] == target[c]:
                matches += 1

        while r < len(s2):
            print(s2[l:r] + " ", end = "")
            if matches == 26:
                print("match!")
                return True
            else:
                print(f"has {matches} matches")

            # increase lower pointer
            lchar = s2[l]
            if seen[lchar] == target[lchar]:
                matches -= 1
            seen[lchar] -= 1
            if seen[lchar] == target[lchar]:
                matches += 1
            l += 1

            # increase upper pointer
            rchar = s2[r]
            if seen[rchar] == target[rchar]:
                print(f"{rchar} = {seen[rchar]} is correct, increasing")
                matches -= 1
            seen[rchar] += 1
            if seen[rchar] == target[rchar]:
                print(f"{rchar} = {seen[rchar]} is correct, increasing")
                matches += 1
            r += 1

        return matches == 26