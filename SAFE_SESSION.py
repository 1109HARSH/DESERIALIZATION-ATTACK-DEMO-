import json

# User session
session = {
    "user": "Alice",
    "role": "admin"
}

# Serialize to JSON
data = json.dumps(session)

print("Stored Session:")
print(data)

# Restore session
restored = json.loads(data)

print("\nSession Restored:")
print(restored)

# store data 
# send data 
# read data 