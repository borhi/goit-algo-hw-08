import heapq


def optimal_merge_cost(heap):
    if len(heap) <= 1:
        return 0, []

    heapq.heapify(heap)
    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        step_cost = a + b
        total_cost += step_cost
        steps.append((a, b, step_cost))
        heapq.heappush(heap, step_cost)

    return total_cost, steps


def main():
    cables = [4, 10, 3, 5, 1]
    print(f"Довжини кабелів: {cables}")

    cost, steps = optimal_merge_cost(cables)
    
    print("Порядок з'єднань:")
    for x, y, c in steps:
        print(f"  {x} + {y} = {c}")
    print(f"Мінімальні загальні витрати: {cost}")


if __name__ == "__main__":
    main()
