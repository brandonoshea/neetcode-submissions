class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        res = []

        for n in nums:
            counts[n] += 1
        for key, val in counts.items():
            freq[val].append(key)

        for i in range(len(nums), 0, -1):   
            for n in freq[i]:
                res.append(n)               
                if len(res) == k:           
                    return res

            

        

