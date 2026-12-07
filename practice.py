for order in data:
    for item in order["items"]:
        if "electronics" in item["tags"]:
            print(order)