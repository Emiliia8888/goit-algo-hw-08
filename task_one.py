import heapq
from typing import List


def min_cost_to_connect_cables(cables):
    if len(cables) <= 1:
        return 0

    # Convert list into a min-heap
    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        # Take two smallest cables
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        # Push the combined cable back
        heapq.heappush(cables, cost)

    return total_cost


def test_sample(cables: List[int]):
    print(",".join(str(c) for c in cables), " : ", min_cost_to_connect_cables(cables))


if __name__ == '__main__':
    test_sample([4, 3, 2, 6]) #29
    test_sample([10]) # 0
    test_sample([5, 7]) # 12
    test_sample([8, 4, 6, 12]) # 58
    test_sample([1, 2, 3]) # 9
    test_sample([1, 1, 1, 1, 1])  # 12

    test_sample([100, 200, 300, 400])  # 1900

