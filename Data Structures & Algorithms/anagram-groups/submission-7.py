class Solution:
    # def anagram(self, text: str) -> List[int]:
    #     count = [0] * 26

    #     for char in text:
    #         count[ord(char) - ord('a')] += 1

    #     return count


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord('a')] += 1

            res[tuple(count)].append(s)

        return list(res.values())
