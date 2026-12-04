from abc import ABC, abstractmethod


"""
Rater limiter class expectations 
    1. We should be able to add new filters
    2. We should be able to add AND/OR condition for a filter
    3. All the filters should be applied when apply method is used
"""

class RateLimiter(ABC):


    def __init__(self):
        self.filterDict = {}

    # main logic
    def canServe(self):
        # applies all the filters with their conditions and this can be non-abstract
        pass

    def upsertFilter(self, filterObject, type, condition):
        self.filterDict[type] = [filterObject, condition]
        return True



