"""
1. First Name: The request’s associated user’s first name.
2. Last Name: The request’s associated user’s last name.
3. IP Address: The IP address from which the request originated.
4. Country: The geographic country associated with the request.
    The task was to implement a system capable of processing a request together
    with its configured rules and applying the relevant rate-limiting behavior.
    The main coding challenge was supporting multiple filtering criteria within a
    configurable rule-evaluation system.
"""
from abc import abstractmethod

"""
Ratelimiting rule : in last x seconds, allow y number of requests
"""


class Filter:

    def __init__(self, maxRequestLimit, operator, filterValue):
        self.maxRequestLimit = maxRequestLimit
        self.operator = operator
        self.filterValue = filterValue

    def isApplicable(self, request):
        return self.extractCriteriaValue(request) == self.filterValue

    @abstractmethod
    def extractCriteriaValue(self, request):
        pass

    def apply(self, request, requestQueue):

        # if not self.isApplicable(request):
        #     return True

        totalRequestWithFilterValue = 0
        for currentRequest in requestQueue:

            if self.extractCriteriaValue(currentRequest) == self.filterValue:
                totalRequestWithFilterValue += 1

        if totalRequestWithFilterValue >= self.maxRequestLimit:
            return False

        return True


class FirstNameFilter(Filter):

    def extractCriteriaValue(self, request):
        return request.first_name

class LastNameFilter(Filter):

    def extractCriteriaValue(self, request):
        return request.last_name

class CountryFilter(Filter):

    def extractCriteriaValue(self, request):
        return request.country


class IPFilter(Filter):

    def extractCriteriaValue(self, request):
        return request.ip


def FilterFactory(type, maxRequestLimit, operator, filterValue):

    # TODO : add param validation

    if type == "first_name":
        return FirstNameFilter(maxRequestLimit, operator, filterValue)

    elif type == "last_name":
        return LastNameFilter(maxRequestLimit, operator, filterValue)

    elif type == "country":
        return CountryFilter(maxRequestLimit, operator, filterValue)

    elif type == "ip":
        return IPFilter(maxRequestLimit, operator, filterValue)

    else:
        raise ValueError("invalid type")