def decrypt(ciphertext, private_key):
    """
    Decrypt a ciphertext using the private key (d, n).
    
    This function supports decrypting a single integer or a list of integers
    (which would arise from encrypting a string).
    
    Args:
        ciphertext (int or list): The encrypted message.
        private_key (tuple): The (d, n) private key.
        
    Returns:
        int or str: The decrypted plaintext.
    """
    d, n = private_key
    
    if isinstance(ciphertext, list):
        # Decrypt each integer and convert back to character
        # m = c^d % n
        return "".join([chr(pow(char, d, n)) for char in ciphertext])
        
    elif isinstance(ciphertext, int):
        # m = c^d % n
        return pow(ciphertext, d, n)
    else:
        raise TypeError("Ciphertext must be an integer or a list of integers")

if __name__ == "__main__":
    # Example usage
    sample_priv_key = (2743, 3337)
    sample_ciphertext = [1906, 2196, 731, 731, 3169]
    print(f"Decrypting {sample_ciphertext} with private key {sample_priv_key}")
    print(f"Plaintext: '{decrypt(sample_ciphertext, sample_priv_key)}'")
