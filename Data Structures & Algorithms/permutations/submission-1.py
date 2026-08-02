class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Base case: a list with 1 element has only 1 permutation
        if len(nums) == 1:
            return [nums]
        
        result = []
        
        # Pick each element one by one
        for i in range(len(nums)):
            chosen = nums[i]
            
            # Slicing creates the smaller remaining list without mutating nums
            remaining = nums[:i] + nums[i+1:]
            
            # Recursively get all permutations for the remaining sub-list
            sub_perms = self.permute(remaining)
            
            # Prepend the chosen element to each sub-permutation
            for p in sub_perms:
                result.append([chosen] + p)
                
        return result