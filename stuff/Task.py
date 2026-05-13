class Task():
    Name :str
    Goal :str
    Completion :bool = False

    def __init__(self, name :str, goal :str):
        self.Name = name
        self.Goal = goal
