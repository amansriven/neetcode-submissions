class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # The stack contains surviving asteroids in their original order.
        # Only a positive asteroid followed by a negative one can collide.
        # Each asteroid is pushed and removed at most once, so this is correct
        # and runs in O(n) time; the stack uses O(n) space.
        survivors = []

        # Resolve any collisions between the current asteroid and the stack top.
        for asteroid in asteroids:
            current_survives = True
            while current_survives and asteroid < 0 and survivors and survivors[-1] > 0:
                top = survivors[-1]
                if top < -asteroid:
                    # The stack's asteroid is smaller, so the current one keeps moving.
                    survivors.pop()
                elif top == -asteroid:
                    # Equal sizes destroy both asteroids.
                    survivors.pop()
                    current_survives = False
                else:
                    # The current asteroid is smaller and is destroyed.
                    current_survives = False

            # Keep the current asteroid if no collision destroyed it.
            if current_survives:
                survivors.append(asteroid)

        # Example: [2, 4, -4, -1] -> [2]; 4 and -4 cancel, then -1 is destroyed.
        # Time: O(n). Space: O(n), not counting the returned list.
        return survivors