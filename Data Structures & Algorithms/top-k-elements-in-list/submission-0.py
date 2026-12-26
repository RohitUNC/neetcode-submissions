from heapq import heappush, heappop
class Solution:
    def topKFrequent(self, nums: List[int], L: int) -> List[int]:
        store = defaultdict(int)
        for n in nums:
            store[n] += 1
        h = []
        for k,v in store.items():
            heappush(h, (-v,k))
        res = []
        while len(res) < L:
            _, k = heappop(h)
            res.append(k)
        return res
        