class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = list(zip(position,speed))
        pos_speed.sort(key= lambda x: x[0], reverse=True) # [(4,2), (1,3)]
        fleet_stack = []

        for pos, speed in pos_speed:
            time = (target - pos)/speed
            fleet_stack.append(time)
            if len(fleet_stack) >= 2 and fleet_stack[-1] <= fleet_stack[-2]:
                fleet_stack.pop()
        
        return len(fleet_stack)