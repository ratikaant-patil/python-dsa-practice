# // # Kadanes Algorithm
# // Kadanes Algorithm says that dont add any negative value in a sum of subarray which make negative answer of all of our sum
# // for example :- ans = 10 + (-11)
# // In this as you see now answer become -1 
# // so that time reset ans to 0 and move to next elements
# // this is what basically kadanes algorithm says to add a greather negative value in a sum which make it negative

# // Main logic:
# // - Keep adding elements to the current sum.
# // - If the current sum becomes negative, reset it to 0.
# // - Keep track of the maximum sum.



class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curSum = 0
        maxSum = nums[0] 
        
        for i in nums:
            curSum += i
            if curSum > maxSum:
                maxSum = curSum
            if curSum < 0:
                curSum = 0
                
        return maxSum

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
obj = Solution()
print(obj.maxSubArray(nums))