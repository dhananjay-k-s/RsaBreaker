"""
ML-KEM (Kyber) Demonstration using pqcrypto.

This module demonstrates the Key Encapsulation Mechanism (KEM) flow
for ML-KEM-512 (formerly known as Kyber-512).

The KEM process involves:
1. Alice generating a keypair (public and secret key).
2. Bob using Alice's public key to encapsulate a shared secret,
   producing a ciphertext and his copy of the shared secret.
3. Alice decapsulating the ciphertext using her secret key
   to recover the exact same shared secret.
"""

import pqcrypto.kem.ml_kem_512 as mlkem

def demonstrate_mlkem():
    print("--- ML-KEM-512 (Kyber) Key Encapsulation Demonstration ---\n")

    # Step 1: Alice generates a keypair
    print("1. Alice is generating her ML-KEM keypair...")
    public_key, secret_key = mlkem.generate_keypair()
    
    print(f"   Alice's Public Key Length: {len(public_key)} bytes")
    print(f"   Alice's Secret Key Length: {len(secret_key)} bytes\n")

    # Step 2: Bob uses Alice's public key to encapsulate a secret
    print("2. Bob is encapsulating a shared secret using Alice's public key...")
    ciphertext, bob_shared_secret = mlkem.encrypt(public_key)
    
    print(f"   Ciphertext Length: {len(ciphertext)} bytes")
    print(f"   Bob's Shared Secret (hex): {bob_shared_secret.hex()[:32]}... ({len(bob_shared_secret)} bytes)\n")

    # Step 3: Alice decapsulates the ciphertext using her secret key
    print("3. Alice receives the ciphertext and decapsulates it using her secret key...")
    # Note: pqcrypto's API for decrypt takes (secret_key, ciphertext)
    alice_shared_secret = mlkem.decrypt(secret_key, ciphertext)
    
    print(f"   Alice's Shared Secret (hex): {alice_shared_secret.hex()[:32]}... ({len(alice_shared_secret)} bytes)\n")

    # Verification
    print("--- Verification ---")
    if alice_shared_secret == bob_shared_secret:
        print("SUCCESS: Both parties share the exact same secret!")
    else:
        print("FAILURE: The shared secrets do not match.")

if __name__ == "__main__":
    try:
        demonstrate_mlkem()
    except Exception as e:
        print(f"Error running ML-KEM demonstration: {e}")
        print("Please ensure pqcrypto is installed: pip install pqcrypto")
