class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1

        maxfreq = 0
        freq_dict = defaultdict(list)

        for num, freq in counts.items():
            freq_dict[freq].append(num)
            maxfreq = max(maxfreq, freq)

        soln = []
        length = 0
        for i in range(maxfreq, 0, -1):
            if i in freq_dict:
                soln.extend(freq_dict[i])
                length += len(freq_dict[i])
            
            if length == k:
                return soln




        # res = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        # soln = []
        # for i in range(k):
        #     soln.append(res[i][0])
        # return soln