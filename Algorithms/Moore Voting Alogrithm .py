# // ### Moore's Voting Algorithm

# // Moore's Voting Algorithm is used to find the element that appears more than **n/2 times** in an array.

# // **Simple logic:**
# // - If the current element is the same as our candidate, increase the count by 1.
# // - If it is different, decrease the count by 1.
# // - If the count becomes 0, choose the next element as the new candidate.
# // - At the end, the candidate is the potential majority element.

# // **Example:** `{1, 2, 2, 1, 1}`

# // 1. First `1`: Count = 1, Candidate = 1
# // 2. Next `2`: Count = 0
# // 3. Next `2`: Count = 1, Candidate = 2
# // 4. Next `1`: Count = 0
# // 5. Next `1`: Count = 1, Candidate = 1

# // **Final Candidate = 1**

# // **Remember:** Every time we find a different element, we cancel out one occurrence of our current candidate. The element that survives is our potential majority element.


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = 0  
        ans = 0
        for i in range(0,len(nums)):
            if freq == 0:
                ans = nums[i]
            freq += 1 if nums[i] == ans else -1
        return ans

obj = Solution()
nums = [1, 2, 2, 1, 1]
print(obj.majorityElement(nums))