class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1

        res = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        soln = []
        for i in range(k):
            soln.append(res[i][0])
        return soln