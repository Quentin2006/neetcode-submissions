class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
        Input: tasks = ["X","X","Y","Y"], n = 2

        ["X","X","Y","Y"]
        cycles = 0

        run x,
        ["X","Y","Y"]
        cycles = 1

        run y,
        ["X","Y"]
        cycles = 2

        we must have n cycles between each equal task, we must wait
        run idle,
        cycles = 3

        run x,
        ["Y"]
        cycles = 4

        run y,
        []
        cycles = 5
        """

        freq = Counter(tasks)
        task_wait = defaultdict()
        tasks_left = tasks
        tasks_left_count = sum(freq.values())

        cycles = 0

        for task in freq.keys():
            task_wait[task] = 0

        while tasks_left_count>0:
            cycles += 1

            # dec all task wait times
            for key in task_wait.keys():
                if task_wait[key] > 0:
                    task_wait[key] -= 1

            # find the next task
            # find one with greatest freq and also avalable
            task = self.find_next_task(freq, task_wait)
            
            if task == "":
                # fast forward
                to_wait = min([ v for v in task_wait.values() if v > 0]) - 1
                cycles += to_wait
                # dec all task wait times
                for key in task_wait.keys():
                    task_wait[key] = max(0, task_wait[key]- to_wait)
                continue

            # run next task

            # update freq, task_wait, tasks_left
            freq[task] -= 1
            task_wait[task] = n+1
            tasks_left_count -= 1


        return cycles

    def find_next_task(self, freq, task_wait) -> str:
        # return task with most occurances and least wait time
        """
        freq = {x:2, y:2}
        task_wait = {x:0, y:0}
        """
        
        tasks_idle = [ v for v in task_wait.values() if v > 0]

        if len(tasks_idle) == len(task_wait):
            return ""


        cur_task = ""
        cur_wait = 9999999
        cur_freq = 0

        for task, freq in freq.items():
            wait = 0 if not task_wait[task] else task_wait[task]
            # if avalible
            if wait == 0 and freq > 0:
                if freq > cur_freq:
                    cur_task = task
                    cur_wait = wait
                    cur_freq = freq

        return cur_task
