import random

def get_small_prime():
    """
    Returns a random small prime number suitable for educational RSA.
    Choices are kept small (e.g., between 11 and 97) to ensure the 
    modulus 'n' is small enough that factorization (like with Shor's 
    algorithm simulation) completes in a reasonable time.
    """
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    return random.choice(primes)

def gcd(a, b):
    """
    Compute the greatest common divisor of a and b.
    This is used to ensure that the public exponent 'e' is coprime to phi(n).
    """
    while b != 0:
        a, b = b, a % b
    return a

def egcd(a, b):
    """
    Extended Euclidean Algorithm.
    Returns (g, x, y) such that a*x + b*y = g = gcd(a, b).
    """
    if a == 0:
        return (b, 0, 1)
    else:
        # Recursively find the gcd and coefficients
        g, x1, y1 = egcd(b % a, a)
        # Update x and y using results of recursive call
        x = y1 - (b // a) * x1
        y = x1
        return (g, x, y)

def mod_inverse(e, phi):
    """
    Compute the modular inverse of e modulo phi step-by-step.
    This finds 'd' such that (d * e) % phi == 1.
    Uses the Extended Euclidean Algorithm.
    Raises ValueError if gcd(e, phi) != 1.
    """
    g, x, y = egcd(e, phi)
    if g != 1:
        raise ValueError(f"Modular inverse does not exist (gcd({e}, {phi}) = {g} != 1)")
    # Ensure the result is positive by performing modulo phi
    return x % phi

def generate_keys():
    """
    Generate the public and private key pair using small primes.
    
    Returns:
        public_key: A tuple (e, n) available to everyone.
        private_key: A tuple (d, n) kept secret.
    """
    # 1. Choose two distinct small prime numbers, p and q
    p = get_small_prime()
    q = get_small_prime()
    while p == q:
        q = get_small_prime()

    # 2. Compute n = p * q
    # This is the modulus for both the public and private keys
    n = p * q

    # 3. Compute Euler's totient function, phi(n) = (p - 1) * (q - 1)
    # This value is kept secret and is used to compute 'd'
    phi = (p - 1) * (q - 1)

    # 4. Choose an integer e such that 1 < e < phi and e is coprime to phi
    # We will pick a small prime to be 'e'
    e = 3
    while gcd(e, phi) != 1:
        e += 1

    # 5. Compute the secret exponent d, which is the modular inverse of e modulo phi
    d = mod_inverse(e, phi)

    # 6. Return both keys
    public_key = (e, n)
    private_key = (d, n)
    
    return public_key, private_key

if __name__ == "__main__":
    pub, priv = generate_keys()
    print(f"Generated Public Key (e, n): {pub}")
    print(f"Generated Private Key (d, n): {priv}")
