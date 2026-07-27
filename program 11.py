import hashlib
text = input("enter message to create hash value:")
SHA256_hash = hashlib.sha256(text.encode()).hexdigest()
print("MD5 Hash:", SHA256_hash)
