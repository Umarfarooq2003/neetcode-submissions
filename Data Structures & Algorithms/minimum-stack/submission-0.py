class MinStack:
    def __init__(self):
        self.val=[]
    def push(self, val: int) -> None:
        return self.val.append(val)
    def pop(self) -> None:
        if self.val is []:
            return null
        return self.val.pop()
    def top(self) -> int:
        if self.val is []:
            return null
        return self.val[-1]
    def getMin(self) -> int:
        if self.val is []:
            return null
        return min(self.val)
        
