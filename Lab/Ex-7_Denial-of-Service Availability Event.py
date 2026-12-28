capacity = 100
requests = int(input("Enter number of requests: "))
print("Server Capacity:", capacity)
print("Incoming Requests:", requests)
if requests > capacity:
    print("Server Overloaded")
    print("Service Unavailable")
else:
    print("Server Working Normally")
    print("Service Available")
