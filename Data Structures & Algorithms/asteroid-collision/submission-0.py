class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        res = []

        for a in asteroids:
            while res and a < 0 and res[-1] > 0:
                collision = a + res[-1]
                if collision < 0:
                    res.pop()
                    continue
                
                if collision == 0:
                    res.pop()
                a = 0

            if a:
                res.append(a)

        return res