
items=[]
def handle_request(request):
    parts = request.split()
    
    if len(parts) != 2:
        return {"status": "error", "msg":"request invalid"}
    method, path = parts
    if method == "GET" and path=="/items":
        return {"status": "success", "data": items}
    if method == "POST" and path == "/items":
        new_data=input("Enter item name: ")
        items.append(new_data)
        return {"status": "created"}
    return {"status": "error", "msg": "Unknown method/path"}
print(handle_request("POST /items"))
print(handle_request("POST /items"))
print(handle_request("GET /items"))
print(handle_request("Delete/items"))