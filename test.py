from filter import FilterFactory
from rate_limiter import RateLimiter
from request import Request

rate_limiter_object = RateLimiter()
first_name_filter = FilterFactory("first_name", 11, 5, "AND")
rate_limiter_object.upsertFilter(first_name_filter, "first_name")
dummy_request1 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request2 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request3 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request4 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request5 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request6 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request7 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)
dummy_request8 = Request(first_name = "shubham", last_name = "prashar", country = "india", ip = "192.168.1.1", timestamp = 10)



print(rate_limiter_object.canServe(dummy_request1))
print(rate_limiter_object.canServe(dummy_request2))
print(rate_limiter_object.canServe(dummy_request3))
print(rate_limiter_object.canServe(dummy_request4))

print(rate_limiter_object.canServe(dummy_request5))
print(rate_limiter_object.canServe(dummy_request6))
print(rate_limiter_object.canServe(dummy_request7))
print(rate_limiter_object.canServe(dummy_request8))

#



