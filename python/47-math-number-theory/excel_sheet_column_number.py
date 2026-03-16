"""
Excel Sheet Column Number
Difficulty: Easy

Problem: Convert Excel column title to its column number (A=1, B=2, ..., Z=26, AA=27, ...).

Example 1:
  Input:  columnTitle = "ZY"...
  Output: 701

"""

def excel_sheet_column_number() -> Any:  # specify return type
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
        columnTitle = 'ZY'
        result = excel_sheet_column_number(columnTitle)
        try:
            assert result == 701, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        columnTitle = 'ZY'
        result = excel_sheet_column_number(columnTitle)
        try:
            assert result == 701, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")