"""
Demonstration of an end-to-end RSA attack using Shor's Algorithm (simulated),
compared with the quantum-resistant ML-KEM protocol.
"""

import sys
import os

# Add root directory to sys.path to easily import our other modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from rsa_demo.rsa_keygen import mod_inverse
from rsa_demo.rsa_encrypt import encrypt
from rsa_demo.rsa_decrypt import decrypt
from shor_attack.shor_simulation import shor_factorize
import pqcrypto.kem.ml_kem_512 as mlkem

def main():
    print("="*65)
    print("       CRYPTOGRAPHY DEMONSTRATION & ATTACK COMPARISON")
    print("="*65)

    # 1. Generate RSA keys (we force p=41, q=43 for Shor's simulation N=1763)
    print("\n[1] GENERATING RSA KEYS (Targeting N=1763 for Shor's Algorithm)")
    p, q = 41, 43
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Choose a small public exponent e coprime to phi. For phi=1680, we can use 11.
    e = 11 
    d = mod_inverse(e, phi)
    
    public_key = (e, n)
    private_key = (d, n)
    
    print(f"    Selected Primes: p={p}, q={q}")
    print(f"    Public Key (e, n): {public_key}")
    print(f"    Private Key (d, n): {private_key}")

    # 2. Encrypt a message
    print("\n[2] ENCRYPTING A MESSAGE WITH RSA")
    # Using a small integer message since N=1763
    message = 883
    print(f"    Original Message: {message}")
    
    ciphertext = encrypt(message, public_key)
    print(f"    Ciphertext: {ciphertext}")

    # 3. Factor the RSA modulus using Shor simulation
    print("\n[3] ATTACKING RSA WITH SHOR'S ALGORITHM")
    print(f"    Eve intercepts public key (e={e}, n={n}) and ciphertext {ciphertext}.")
    print(f"    Eve runs Shor's Algorithm on a Quantum Computer to factor N={n}...\n")
    
    factors = shor_factorize(n)
    
    if not factors or len(factors) != 2:
        print("    Shor's algorithm failed to find factors. Exiting.")
        return
        
    recovered_p, recovered_q = factors
    print(f"\n    Shor's Algorithm returned factors: p={recovered_p}, q={recovered_q}")

    # 4. Recover the private key
    print("\n[4] RECOVERING THE PRIVATE KEY")
    recovered_phi = (recovered_p - 1) * (recovered_q - 1)
    recovered_d = mod_inverse(e, recovered_phi)
    recovered_private_key = (recovered_d, n)
    
    print(f"    Recovered Private Key (d, n): {recovered_private_key}")
    
    if recovered_private_key == private_key:
        print("    SUCCESS: Eve has correctly recovered Alice's private key!")
    else:
        # Note: (recovered_d, n) could be an equivalent private key due to modulo arithmetic, 
        # but in this small example it usually matches exactly.
        print("    NOTE: Eve has recovered an equivalent private key.")

    # 5. Decrypt the message
    print("\n[5] DECRYPTING THE MESSAGE AS EVE")
    recovered_message = decrypt(ciphertext, recovered_private_key)
    print(f"    Recovered Message: {recovered_message}")
    
    if recovered_message == message:
        print("    SUCCESS: Eve has successfully read the intercepted message!")

    # 6. Demonstrate ML-KEM key exchange
    print("\n" + "="*65)
    print("     POST-QUANTUM CRYPTOGRAPHY: ML-KEM (KYBER)")
    print("="*65)
    print("\n[6] ML-KEM SECURE KEY EXCHANGE")
    print("    Alice and Bob switch to ML-KEM to protect against Quantum Attacks.")
    
    print("\n    a. Alice generates an ML-KEM keypair...")
    mlkem_pk, mlkem_sk = mlkem.generate_keypair()
    
    print("    b. Bob encapsulates a shared secret using Alice's public key...")
    kem_ciphertext, bob_shared_secret = mlkem.encrypt(mlkem_pk)
    
    print("    c. Alice decapsulates the ciphertext using her secret key...")
    alice_shared_secret = mlkem.decrypt(mlkem_sk, kem_ciphertext)
    
    print("")
    if alice_shared_secret == bob_shared_secret:
        print("    SUCCESS: Alice and Bob share a secure symmetric key!")
        print(f"    Shared Secret (hex): {alice_shared_secret.hex()[:32]}...")

    # 7. Explain why Shor's algorithm does not break ML-KEM
    print("\n[7] WHY SHOR'S ALGORITHM FAILS AGAINST ML-KEM")
    print("    Shor's Algorithm works by finding the period of a modular exponential")
    print("    function, which efficiently solves the Hidden Subgroup Problem for")
    print("    abelian (commutative) groups. This completely breaks integer")
    print("    factorization (RSA) and discrete logarithms (Diffie-Hellman, ECC).")
    print("")
    print("    ML-KEM (Kyber) relies on the Module Learning With Errors (MLWE) problem.")
    print("    This involves solving systems of linear equations over bounded lattices")
    print("    with intentionally added random noise. This problem does NOT map to the")
    print("    abelian Hidden Subgroup Problem. Therefore, Shor's algorithm cannot be ")
    print("    used to find the period or expose the hidden noise, leaving ML-KEM ")
    print("    secure against all known quantum computer attacks.")
    print("\n" + "="*65)

if __name__ == "__main__":
    main()
