# DESERIALIZATION-ATTACK-DEMO

# Python Pickle vs JSON Security Demo

This project was created for my Computer Security class presentation. It demonstrates the difference between Python Pickle deserialization and JSON deserialization, and explains why JSON is generally considered safer when handling untrusted data.

## Project Overview

The project contains two simple Python programs that store and restore a user session.

The first program uses Python's Pickle module, while the second uses JSON. Both programs produce the same output, but they differ significantly from a security perspective.

## Files

* `pickle_demo.py` – Demonstrates serialization and deserialization using Pickle
* `json_demo.py` – Demonstrates serialization and deserialization using JSON
* `README.md` – Project documentation

## How to Run

Run the Pickle demo:

```bash
python pickle_demo.py
```

Run the JSON demo:

```bash
python safe_session.py
```

## Pickle Deserialization

Pickle is a Python module used to serialize and deserialize Python objects.

Features:

* Stores Python objects
* Restores Python objects
* Preserves object structure

Security concern:

* `pickle.loads()` should never be used with untrusted data because Pickle can execute object reconstruction logic during deserialization.

## JSON Deserialization

JSON is a lightweight data-interchange format commonly used in web applications and APIs.

Features:

* Stores data only
* Easy to read and exchange
* Widely supported across programming languages

Security advantage:

* JSON does not execute code during deserialization and is therefore safer for handling untrusted input.

## Key Difference

| Pickle                           | JSON                      |
| -------------------------------- | ------------------------- |
| Stores Python objects            | Stores data only          |
| Can reconstruct objects          | Restores data structures  |
| May execute reconstruction logic | Does not execute code     |
| Unsafe for untrusted input       | Safer for untrusted input |

## Conclusion

Although both programs restore the same session data, they work differently internally. Pickle is useful for Python object persistence but should not be used with untrusted data. JSON is generally the safer choice because it treats information as data rather than executable instructions.

This project demonstrates an important security principle: **always separate code from data.**
