import hashlib
text = input("enter message to create hash value:")
SHA512_hash = hashlib.sha512(text.encode()).hexdigest()
print("MD5 Hash:", SHA512_hash)
