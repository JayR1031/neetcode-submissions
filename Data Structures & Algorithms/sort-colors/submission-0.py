class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """

        if not nums:
            return

        red = 0
        white = 1
        blue = 2

        zeros = 0
        ones = 0
        twos = 0

        for i in range(len(nums)):
            if nums[i] == red:
                zeros += 1
            elif nums[i] == white:
                ones += 1
            else:
                twos += 1

        nums[:] = [red] * zeros + [white] * ones + [blue] * twos
                


        