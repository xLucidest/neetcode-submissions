class Solution:
    # def anagram(self, text: str) -> Dict[str, int]:
    #     count = {}
    #     for char in text:
    #         if char in count:
    #             count[char] += 1
    #         else:
    #             count[char] = 1

    #     return count


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            res[key].append(s)

        return list(res.values())



        # counts = {}

        # for s in strs:
        #     k = tuple(sorted(self.anagram(s).items()))
        #     if k in counts:
        #         counts[k].append(s)
        #     else:
        #         counts[k] = [s]

        # return list(counts.values())
