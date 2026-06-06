import pickle

# User session 
session = {
    "user": "Alice",
    "role": "admin"
}

# Serialize session
data = pickle.dumps(session)

print("Serialized Session:")
print(data)

# Restore session
restored = pickle.loads(data)

print("\nSession Restored:")
print(restored)

# can store python objects
# can run code during loading
# can store instructions 