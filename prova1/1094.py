'''
1094. Car Pooling (Medium)

There is a car with capacity empty seats. The vehicle only drives east (i.e., it cannot turn around and drive west).

You are given the integer capacity and an array trips where trips[i] = [numPassengersi, fromi, toi] indicates that the ith trip has numPassengersi passengers and the locations to pick them up and drop them off are fromi and toi respectively. The locations are given as the number of kilometers due east from the car's initial location.

Return true if it is possible to pick up and drop off all passengers for all the given trips, or false otherwise.
'''
import heapq

class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        heap = list()
        for num, start, end in trips:
            heap.append((start, num))
            heap.append((end, -num))
        heapq.heapify(heap)
        while len(heap) != 0:
            capacity -= heapq.heappop(heap)[1]
            if capacity < 0: return False
        return True
