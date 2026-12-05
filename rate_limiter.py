"""
Rater limiter class expectations 
    1. We should be able to add new filters
    2. We should be able to add AND/OR condition for a filter
    3. All the filters should be applied when apply method is used


Bug :
    - Filters store where it passes but over all we had rejected the request when all the conditions
        were coupled
"""
from collections import deque

class RateLimiter():


    def __init__(self, windowSizeInSeconds):
        self.filter_dict = {}
        self.requestQueue = deque([])
        self.windowSizeInSeconds = windowSizeInSeconds


    def evict(self, currentTimestamp):
        while self.requestQueue:
            if currentTimestamp - self.requestQueue[0].timestamp >= self.windowSizeInSeconds:
                self.requestQueue.popleft()
            else:
                break

    def canServe(self, request):

        """
        Step 1 : evict
        step 2 : Apply the filters
        step 3 : based on overall res, append or reject the request
        step 4 : return res
        """

        # assuming this timestamp is the latest
        self.evict(request.timestamp)

        if len(self.filter_dict) == 0:
            raise Exception("no filters to apply")


        res = None
        for filter_name in self.filter_dict:

            filter = self.filter_dict[filter_name]
            currRes = filter.apply(request, self.requestQueue)

            ## BUG : filter that does not match should be skipped

            if  not filter.isApplicable(request):
                continue

            if res is None:
                res = currRes
            else:
                if filter.operator == "AND":
                    res = res and currRes
                else:
                    res = res or currRes

            print(filter_name,"was successfully applied!")

        if res is None:
            return True

        if res is True:
            self.requestQueue.append(request)

        return res


    def upsertFilter(self, filter_object, type):
        self.filter_dict[type] = filter_object
        return True
