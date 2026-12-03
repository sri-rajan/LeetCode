def twoSum(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: List[int]
    """
    target_list = {}
    for i in range(len(nums)):
        curr = nums[i]
        target_value = target - curr
        print("this si curr nad targetValue", curr, target_value)
        if target_value in target_list:
            return [target_list[target_value], i]
        target_list[nums[i]] = i


answer = twoSum([2, 7, 11, 15], 9)
print("thsi si answer", answer)
