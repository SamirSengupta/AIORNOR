import sys
print(f"Python executable: {sys.executable}")
try:
    import flask
    print("flask imported")
    import flask_cors
    print("flask_cors imported")
    import transformers
    print("transformers imported")
    import torch
    print("torch imported")
except ImportError as e:
    print(f"ImportError: {e}")
except Exception as e:
    print(f"Error: {e}")
