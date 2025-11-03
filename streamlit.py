 import json

age = 20

if age >= 18:
    result = {"status": "success", "message": "You are eligible to vote"}
else:
    result = {"status": "failed", "message": "You are not eligible to vote"}

print(json.dumps(result, indent=4))
 
