class Solution:
    def anagram(self, text: str) -> Dict[str, int]:
        count = {}
        for char in text:
            if char in count:
                count[char] += 1
            else:
                count[char] = 1

        return count


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counts = {}

        for i, s in enumerate(strs):
            k = tuple(sorted(self.anagram(s).items(), key=lambda x: x[0]))
            if k in counts:
                counts[k].append(s)
            else:
                counts[k] = [s]

        # print(counts)

        soln = []
        for k, v in counts.items():
            soln.append(v)
        
        return soln

