import json

def log_request(request_data):
    with open('endpoints_data.json', 'r+') as f:
        file_data = json.load(f)
        file_data.append(request_data)
        f.seek(0)
        json.dump(file_data, f, indent=4)
    
    
    
    
#     [
# {
# "url": "/atbash",
# "method": "POST",
# "stats": {
# "total_requests_received": 12,
# "avg_handling_time": 10.4
# }
# }
# ]
