class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        nums.sort()

        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                return True
        return False
        
        
        
        
        # for i in range(len(nums)-1):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]==nums[j]:
        #             return True 
        # return False

        # or 

        # seen = set()
        # for i in nums:
        #     if i in seen:
        #         return True
            
        #     seen.add(i)

        # return False