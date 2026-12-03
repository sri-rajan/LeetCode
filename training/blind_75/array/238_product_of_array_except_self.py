def productExceptSelf(nums):
    numLen = len(nums)
    if not numLen or numLen < 2:
        return numLen
    l_product = [0] * numLen
    r_product = [0] * numLen
    l_product[0] = nums[0]
    r_product[numLen - 1] = nums[numLen - 1]
    final = [0] * numLen
    for i in range(1, numLen):
        l_product[i] = l_product[i - 1] * nums[i]
    for i in range(numLen - 2, -1, -1):
        r_product[i] = r_product[i + 1] * nums[i]
    final[0] = r_product[1]
    final[numLen - 1] = l_product[numLen - 2]
    for i in range(1, numLen - 1):
        final[i] = l_product[i - 1] * r_product[i + 1]
    print(l_product, r_product, "this is numbers>>>")
    return final


def productExpectSelf1(nums):
    total = 1
    zero_count = 0
    for i in range(len(nums)):
        if nums[i] == 0:
            zero_count += 1
        else:
            total *= nums[i]
        if zero_count > 1:
            return [0 for num in nums]
    print(zero_count, total)
    if zero_count == 1:
        return [total if num == 0 else 0 for num in nums]
    else:
        return [total // num for num in nums]


nums = [1, 2, 3, 4]  # [24,12,8,6]
nums2 = [-1, 1, 0, -3, 3]  # [0,0,9,0,0]
answer = productExpectSelf1(nums)
print("tis is answer>>>", answer)
