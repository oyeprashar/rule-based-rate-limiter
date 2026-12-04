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


"""
Ratelimiting rule : in last x seconds, allow y number of requests
"""



from abc import abstractmethod
from collections import deque, defaultdict


class Filter:

    def __init__(self, timeWindow, maxRequestLimit, operator):
        self.requestQueueMap = defaultdict(deque)
        self.timeWindow = timeWindow
        self.maxRequestLimit = maxRequestLimit
        self.operator = operator

    def getCurrentRequestQueue(self, criteriaValue):
        return self.requestQueueMap[criteriaValue]

    def evict(self, currentTimestamp, criteriaValue):
        requestQueue = self.getCurrentRequestQueue(criteriaValue)
        while requestQueue:
            if currentTimestamp - requestQueue[0].timestamp >= self.timeWindow:
                requestQueue.popleft()
            else:
                break

    @abstractmethod
    def getCriteriaValue(self, request):
        """
        example : extract name/ip/etc from the request and return it
        """
        pass

    def apply(self, request):

        criteriaValue = self.getCriteriaValue(request)

        if criteriaValue is None:
            return False

        self.evict(request.timestamp, criteriaValue)
        requestQueue = self.getCurrentRequestQueue(criteriaValue)
        if len(requestQueue) == self.maxRequestLimit:
            return False

        requestQueue.append(request)
        return True

class FirstNameFilter(Filter):

    def getCriteriaValue(self, request):
        return request.first_name


class LastNameFilter(Filter):

    def getCriteriaValue(self, request):
        return request.last_name


class CountryFilter(Filter):

    def getCriteriaValue(self, request):
        return request.country


class IPFilter(Filter):

    def getCriteriaValue(self, request):
        return request.ip


def FilterFactory(type,timeWindow, maxRequestLimit, operator):

    # TODO : add param validation

    if type == "first_name":
        return FirstNameFilter(timeWindow, maxRequestLimit, operator)

    elif type == "last_name":
        return FirstNameFilter(timeWindow, maxRequestLimit, operator)

    elif type == " country":
        return LastNameFilter(timeWindow, maxRequestLimit, operator)

    elif type == "ip":
        return IPFilter(timeWindow, maxRequestLimit, operator)

    else:
        raise ValueError("invalid type")