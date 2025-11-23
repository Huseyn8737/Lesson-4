# class MyIterator:
#     def __init__(self,start,end):
#         self.current=start
#         self.end=end
#
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current<=self.end:
#             value=self.current
#             self.current+=1
#             return value
#         else:
#             return StopIteration
#
# numbers=MyIterator(1,5)
# for num in numbers:
#     print(num)

# def my_generator(start,end):
#     while start<=end:
#         yield start
#         start+=1
#
# my_generator(5,24)
# for num in gen:
#     print(num)



import unittest
import logging
from stat import filemode

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='application.log',
    filemode='w'
)

def simple_function(a,b):
    logging.info("Operation started!")
    try:
        result=a/b
    except ZeroDivisionError:
        logging.error("User tried to divide error")
        return None
    logging.info(f"Operation's result: {result}")
    return result

class TestLogging(unittest.TestCase):
    def test_logging(self):
        simple_function(10,5)
        simple_function(10,0)

if __name__=="__main__":
    unittest.main()