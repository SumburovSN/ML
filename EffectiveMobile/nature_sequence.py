# nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]

nums = [i for i in range(1, 10001)]
print(nums[:15], len(nums))

nums.pop(500)
print(nums[495:505], len(nums))

def missing_number_my(nums: list[int]):
    if len(nums) == 3:
        if nums[0] + 1 == nums[1]:
            return nums[1] + 1
        else:
            return nums[0] + 1
    if len(nums) == 2:
        return nums[0] + 1
    else:
        left = nums[:len(nums) // 2]
        right = nums[len(nums) // 2:]
        if len(left) - 1 != left[-1] - left[0]:
            return missing_number_my(left)
        else:
            return missing_number_my(right)

def missing_number_rec(nums: list[int], left=0, right=None) -> int:
    if right is None:
        right = len(nums) - 1

    if right - left == 1:
        return nums[left] + 1

    mid = (left + right) // 2
    if nums[mid] - nums[left] != mid - left:
        return missing_number(nums, left, mid)
    else:
        return missing_number(nums, mid, right)

def missing_number(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1

    while right - left > 1:
        mid = (left + right) // 2
        if nums[mid] - nums[left] != mid - left:
            right = mid
        else:
            left = mid

    return nums[left] + 1

print(missing_number(nums), missing_number_my(nums))