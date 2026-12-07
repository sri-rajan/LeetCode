def maxSubArray(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    if not nums or not len(nums):
        return 0

    temp_sum = nums[0]
    max_sum = temp_sum
    for i in range(1, len(nums)):
        curr_total = temp_sum + nums[i]
        if curr_total < nums[i]:
            temp_sum = nums[i]
            max_sum = max(max_sum, nums[i])
        else:
            temp_sum = curr_total
            max_sum = max(max_sum, temp_sum)
    return max(temp_sum, max_sum)


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]  # 6
answers = maxSubArray(nums)
print("this is answer", answers)
