def getNumberOfPairs(arr, lowerLimit, upperLimit):
    # Sort array for binary search
    arr.sort()
    n = len(arr)
    
    import bisect
    total_pairs = 0

    for i in range(n):
        # For each arr[i], find the valid range for arr[j]
        low_val = lowerLimit - arr[i]
        high_val = upperLimit - arr[i]
        
        # Find the first index where arr[j] >= low_val
        left = bisect.bisect_left(arr, low_val)
        # Find the last index where arr[j] <= high_val
        right = bisect.bisect_right(arr, high_val)
        
        # Count valid j’s for this i
        count = right - left
        total_pairs += count

    return total_pairs


if __name__ == "__main__":
    # Example test
    arr = [5, 10, 15, 25]
    lowerLimit = 21
    upperLimit = 29
    print(getNumberOfPairs(arr, lowerLimit, upperLimit))  # Expected output: 6
