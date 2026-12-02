class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        re = float('inf')
        
        for i in range(n - 2):
            # Skip duplicate values for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            l, r = i + 1, n - 1
            while l < r:
                t = nums[i] + nums[l] + nums[r]
                
                # Update closest sum if current sum is closer to target
                if abs(t - target) < abs(re - target):
                    re = t
                
                # Move pointers based on comparison with target
                if t == target:
                    return t
                elif t < target:
                    l += 1
                else:
                    r -= 1
                    
        return re
