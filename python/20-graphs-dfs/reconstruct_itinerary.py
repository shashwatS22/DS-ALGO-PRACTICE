"""
Reconstruct Itinerary
Difficulty: Hard

Problem: Given a list of airline tickets [from, to], reconstruct the itinerary starting from "JFK" in lexicographic order. All tickets must be used.

Example 1:
  Input:  tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]...
  Output: ["JFK","MUC","LHR","SFO","SJC"]

Time: O(E log E), Space: O(V+E)

"""

def reconstruct_itinerary(s: str, t: str) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tickets = [['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']]
        result = reconstruct_itinerary(tickets)
        try:
            assert result == ['JFK', 'MUC', 'LHR', 'SFO', 'SJC'], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tickets = [['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']]
        result = reconstruct_itinerary(tickets)
        try:
            assert result == ['JFK', 'MUC', 'LHR', 'SFO', 'SJC'], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")