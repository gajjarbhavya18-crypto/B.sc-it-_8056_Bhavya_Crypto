import hashlib
text = input("enter message to create hash value:")
SHA1_hash = hashlib.sha1(text.encode()).hexdigest()
print("MD5 Hash:", SHA1_hash)
