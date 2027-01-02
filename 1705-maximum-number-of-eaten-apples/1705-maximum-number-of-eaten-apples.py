class Solution:
    def eatenApples(self, apples: list[int], days: list[int]) -> int:
        heap = []
        total = 0
        i = 0

        while i < len(apples) or heap:
            if i < len(apples) and apples[i] > 0:
                rotten_day = i + days[i]
                heapq.heappush(heap, (rotten_day, apples[i]))

            while heap and heap[0][0] <= i:
                heapq.heappop(heap)

            if heap:
                rotten_day, count = heapq.heappop(heap)

                total += 1
                count -= 1

                if count > 0:
                    heapq.heappush(heap, (rotten_day, count))

            i += 1

        return total