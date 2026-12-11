
def flattenList(nums , result=[]):
    for num in nums:
        if isinstance(num , list):
            flattenList(num)
        else :
            result.append(num)
    return result


nums = [[1, 2], 3, [4, [5, 6]], 7]
print(flattenList(nums))


