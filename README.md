# Rule Based Rate Limiter


implementing a rate limiter that evaluates incoming requests against a collection of configurable rules. The input consisted of an individual request and a set of rate-limiting rules. Each rule included a filtering policy that could evaluate different attributes associated with the request.

Supported Filtering Attributes

The rules could filter requests based on:
- First Name: The request’s associated user’s first name.
- Last Name: The request’s associated user’s last name.
- IP Address: The IP address from which the request originated.
- Country: The geographic country associated with the request.
The task was to implement a system capable of processing a request together with its configured rules and applying the relevant rate-limiting behavior. The main coding challenge was supporting multiple filtering criteria within a configurable rule-evaluation system.