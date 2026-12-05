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
        self.filterDict = {}
        self.requestQueue = deque([])
        self.windowSizeInSeconds = windowSizeInSeconds

    def decrementFiltersCounters(self, request):

        for filterName in self.filterDict:

            if self.filterDict[filterName].isApplicable(request):
                self.filterDict[filterName].requestInWindow -= 1


    def incrementFiltersCounters(self, request):

        for filterName in self.filterDict:

            if self.filterDict[filterName].isApplicable(request):
                self.filterDict[filterName].requestInWindow += 1

    def evict(self, currentTimestamp):
        while self.requestQueue:
            if currentTimestamp - self.requestQueue[0].timestamp >= self.windowSizeInSeconds:
                evictedRequest = self.requestQueue.popleft()
                self.decrementFiltersCounters(evictedRequest)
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

        if len(self.filterDict) == 0:
            raise Exception("no filters to apply")


        res = None
        for filter_name in self.filterDict:

            filter = self.filterDict[filter_name]
            currRes = filter.apply()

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
            self.requestQueue.append(request)
            return True

        if res is True:

            self.incrementFiltersCounters(request)

        return res


    def upsertFilter(self, filter_object, type):
        self.filterDict[type] = filter_object
        return True
