def maxProduct(nums):
    if not nums:
        return
    result = nums[0]
    max_prod = result
    min_prod = result

    for i in range(1, len(nums)):
        curr = nums[i]
        max_temp = max(curr, max_prod * curr, min_prod * curr)
        min_prod = min(curr, max_prod * curr, min_prod * curr)
        max_prod = max_temp
        result = max(max_prod, result)
    return result


nums = [2, 3, -2, 4]  # 6
answer = maxProduct(nums)
print("this is answer ", answer)
