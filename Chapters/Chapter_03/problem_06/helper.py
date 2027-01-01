# When run directly (python helper.py), Python sets __name__ to "__main__".
# When imported into another file, Python sets __name__ to the module's name ("helper").

print(f"The value of __name__ is: {__name__}")