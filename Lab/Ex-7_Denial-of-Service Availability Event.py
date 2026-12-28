capacity = 1000
requests = [250, 780, 1250, 1800]
for minute, count in enumerate(requests, 1):
    status = "Within capacity" if count <= capacity else "Capacity exceeded"
    print("Minute", minute, ":", count, "requests -", status)
