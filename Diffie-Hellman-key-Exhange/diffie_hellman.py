n = 11
g = 7

x = int(input("Enter Alice's private key (x): "))
y = int(input("Enter Bob's private key (y): "))

A = (g ** x) % n
B = (g ** y) % n

print("Alice's public key (A):", A)
print("Bob's public key (B):", B)

k1 = (B ** x) % n
k2 = (A ** y) % n

print("Alice's shared secret:", k1)
print("Bob's shared secret:", k2)

if k1 == k2:
    print("Shared secret keys match!")