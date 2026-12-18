# 11. Container With Most Water

# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

# Find two lines that together with the x-axis form a container, such that the container contains the most water.

# Return the maximum amount of water a container can store.

# Notice that you may not slant the container.

# Example 1:

# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49

# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
# Example 2:

# Input: height = [1,1]
# Output: 1


# Constraints:

# n == height.length
# 2 <= n <= 105
# 0 <= height[i] <= 104



# Logic is like
# 1. Take Two Pointer One start from 0 and another start from len of size - 1
# 2. take min value from both pointer which was our height
# 3. from right pointer minus left pointer that is our width
# 4. no how much water it holds to get it use hight * width
# 5. now just check which values is greather if greather value find replace it that's it


class Solution:
    def maxArea(self, height: list[int]) -> int:

        # we are using two pointer solution here so that why we need left pointer
        # and right pointer and always remeber right pointer is -1 than from acutal size
        leftPointer = 0
        rightPointer = len(height) - 1

        # Now we are creating a variable called maxWater and assign value 0 to it
        # because we when we compare our maxWater with another values so it will get stored in maxWater
        maxWater = 0

        # Now we are using while loop because when our LP or RP get Cross with each other then loop should stop
        while(leftPointer < rightPointer):
            # here we are taking minimal height because minimal height just store value
            # if we get max height then water will get overflow
            ht = min(height[leftPointer] , height[rightPointer])

            # here we are taking width simply by rightPointer - leftPointer
            # from big values minasing small values
            width = rightPointer - leftPointer

            # here we will calculate how much water is storing in current values
            # just by simply multiplying height and widht 
            currentWater = ht * width

            # Now we have to check maxWater or currentWater which have maximum value we are going to store in maxWater variable
            maxWater = max(maxWater , currentWater)

            # here we are moving our pointer to right and left depending upon condition 
            # which is if left pointer smaller than +1 in left Pointer 
            # if right pointer is smaller then -1 in right Pointer
            if height[leftPointer] < height[rightPointer]:
                leftPointer += 1
            else :
                rightPointer -= 1

        # here we return acutal maxWater
        return maxWater

so = Solution()
print(so.maxArea([1,8,6,2,5,4,8,3,7]))