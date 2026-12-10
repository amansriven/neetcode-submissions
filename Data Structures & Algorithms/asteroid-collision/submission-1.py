class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        res = []
        
        for r in range(len(asteroids)):
            if r == 0:
                res.append(asteroids[r])
                continue
            
            if res:
                if res[-1] > 0 and asteroids[r] < 0:
                    if abs(res[-1]) > abs(asteroids[r]):
                        continue
                    else:
                        x = res.pop()
                        if abs(x) < abs(asteroids[r]):
                            res.append(asteroids[r])
                        continue
            res.append(asteroids[r])

        return res
