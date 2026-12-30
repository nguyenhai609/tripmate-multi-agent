from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
# res = tavily_search("What is the current price of gold in Vietnam?")
# print(res)

res_flight = search_flights("Plan a 7 days ha noi trip from ho chi minh")
print(res_flight)