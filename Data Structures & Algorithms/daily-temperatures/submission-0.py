class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = []

        for i in range(len(temperatures)):
            count = 0
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    count+=1
                    results.append(count)
                    break
                else:
                    count+=1
            else:
                results.append(0)
        return results
