"""
4Sum II
Difficulty: Medium

Problem: Given four integer arrays each of length n, count how many tuples (i,j,k,l) satisfy nums1[i]+nums2[j]+nums3[k]+nums4[l] == 0.

Example 1:
  Input:  nums1=[1,2], nums2=[-2,-1], nums3=[-1,2], nums4=[0,2]...
  Output: 2

Time: O(n²), Space: O(n²)

"""

def four_sum_ii(nums: list[int]) -> Any:  # specify return type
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
        nums1 = [1, 2]
        nums2 = [-2, -1]
        nums3 = [-1, 2]
        nums4 = [0, 2]
        result = four_sum_ii(nums1, nums2, nums3, nums4)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums1 = [1, 2]
        nums2 = [-2, -1]
        nums3 = [-1, 2]
        nums4 = [0, 2]
        result = four_sum_ii(nums1, nums2, nums3, nums4)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")