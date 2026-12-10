class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(start, end):
            previous_two = 0
            previous_one = 0

            for i in range(start, end):
                rob_current = previous_two + nums[i]
                skip_current = previous_one

                current = max(rob_current, skip_current)

                previous_two = previous_one
                previous_one = current
            return previous_one

        exclude_last = rob_linear(0, len(nums) - 1)
        exclude_first = rob_linear(1, len(nums))

        return max(exclude_last, exclude_first)

        