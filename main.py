class MyIterator:
    def __init__(self,start,end):
        self.current=start
        self.end=end

    def __iter__(self):
        return self
    def __next__(self):
        if self.current<=self.end:
            value=self.current
            self.current+=1
            return value
        else:
            return StopIteration

numbers=MyIterator(1,5)
for num in numbers:
    print(num)