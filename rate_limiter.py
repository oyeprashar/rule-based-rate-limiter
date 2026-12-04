"""
Rater limiter class expectations 
    1. We should be able to add new filters
    2. We should be able to add AND/OR condition for a filter
    3. All the filters should be applied when apply method is used
"""

class RateLimiter():


    def __init__(self):
        self.filter_dict = {}

    def canServe(self, request):

        if len(self.filter_dict) == 0:
            raise Exception("no filters to apply")

        res = None
        for filter_name in self.filter_dict:

            filter = self.filter_dict[filter_name]
            currRes = filter.apply(request)

            if res is None:
                res = currRes
            else:

                if filter.operator == "AND":
                    res = res and currRes
                else:
                    res = res or currRes

            print(filter_name,"was successfully applied!")
        return res


    def upsertFilter(self, filter_object, type):
        self.filter_dict[type] = filter_object
        return True
