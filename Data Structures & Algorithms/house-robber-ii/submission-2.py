class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses):
            previous_two = 0
            previous_one = 0

            for money in houses:
                current = max(previous_two + money , previous_one)
                
                previous_two = previous_one
                previous_one = current

            return previous_one
        case_one = rob_linear(nums[:-1])
        case_two = rob_linear(nums[1:])

        return max(case_one, case_two)