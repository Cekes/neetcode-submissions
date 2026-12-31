class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = [(position[i], speed[i]) for i in range(len(position))]
        pos_speed_sorted = sorted(pos_speed, key = lambda x: x[0], reverse = True)

        position_sorted = []
        speed_sorted = []
        for p, s in pos_speed_sorted:
            position_sorted.append(p)
            speed_sorted.append(s)
        
        time_stack = []
        times = []
        for i in range(len(position_sorted)):
            time = (target - position_sorted[i]) / speed_sorted[i]
            times.append(time)
            if not time_stack or time > time_stack[-1]:
                time_stack.append(time)
        
        return len(time_stack)




        