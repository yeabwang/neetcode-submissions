class Solution:

    def evalRPN(self, tokens: List[str]):
        nums = []

        for char in tokens:
            if char == "+":
                nums.append(nums.pop()+ nums.pop())
            elif char == "-":
                first, second = nums.pop(), nums.pop()
                nums.append(second - first)
            elif char == "*":
                nums.append(nums.pop() * nums.pop())
            elif char == "/":
                first, second = nums.pop(), nums.pop()
                nums.append(int(second / first))
            else:
                nums.append(int(char))
        return nums[0]
