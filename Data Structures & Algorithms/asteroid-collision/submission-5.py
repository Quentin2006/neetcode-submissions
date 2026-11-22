class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        """
        i == astroid pos in space
        abs(astroids[i]) == size
        astroids[i] sign == direction, + == right, - == left
        all astroids move at the same speed

        find state of all astroids after all collisions

        if 2 asteroids meet, the smaller of the 2 explode (pop from arr)
                           , if the same size both explode

        2 astroids moving in the same dir will never meet


        EXAMPLE:

        Input: asteroids = [2,4,-4,-1]

        Output: [2]




        [2,4,-4,-1]

        i=0 and i=1 will never collide

        i=1 and i=2 will collide, so

        [2,-1]

        a[0] > a[1], so

        [2]


        use a stack

        rules:

        // if they go in the oppisite dir 
        if stack.top()>0 and cur astroid < 0 or stack.top()<0 and cur astroid > 0:

            if abs(stack.top()) < abs(cur astroid):
                stack.pop()
                stack.push(cur astroid)
            elif abs(stack.top()) == abs(cur astroid):
                stack.pop()
            else:
                stack.push(cur astroid)
        else:
            stack.push(cur astroid)
            

        if 2 asteroids meet, the smaller of the 2 explode (pop from arr)
                           , if the same size both explode

        2 astroids moving in the same dir will never meet
        """

        stack = [asteroids[0]]

        for i in range(1,len(asteroids)):
            cur_a = asteroids[i]
            # if they go in the oppisite dir 
            if len(stack) > 0 and (stack[-1] > 0 and cur_a < 0 or stack[-1] < 0 and cur_a > 0):
                if abs(stack[-1]) < abs(cur_a):
                    stack.pop()
                    stack.append(cur_a)
                elif abs(stack[-1]== abs(cur_a)):
                    stack.pop()
                else:
                    stack.append(cur_a)
            else:
                stack.append(cur_a)


        # specil case for checking last val
        print(stack)
        
        if len(stack) >= 2 and (stack[-2] > 0 and stack[-1] < 0 or stack[-2] < 0 and stack[-1] > 0):
            # decide which one to pop
            top = stack[-1]

            # remove stack[-2]
            if abs(stack[-2]) < abs(stack[-1]):
                stack.pop()
                stack.pop()
                stack.append(top)
            # remove stack[-1]
            elif abs(stack[-2]) > abs(stack[-1]):
                stack.pop()

            # remove both 
            elif abs(stack[-2] == abs(stack[-1])):
                stack.pop()
                stack.pop()
        


        return stack

            



            



