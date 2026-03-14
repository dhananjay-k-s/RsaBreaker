def encrypt(message, public_key):
    """
    Encrypt a message using the public key (e, n).
    
    This function supports encrypting a single integer or a string.
    If an integer is provided, it returns a single encrypted integer.
    If a string is provided, it encrypts each character independently.
    
    Args:
        message (int or str): The plaintext message to encrypt.
        public_key (tuple): The (e, n) public key.
        
    Returns:
        int or list: The ciphertext.
    """
    e, n = public_key
    
    if isinstance(message, str):
        # Encrypt each character's ASCII value
        # ciphertext = m^e % n
        return [pow(ord(char), e, n) for char in message]
    
    elif isinstance(message, int):
        # Ensure the message is smaller than the modulus n
        if message < 0 or message >= n:
            raise ValueError(f"For integer messages, value must be between 0 and {n-1}")
        
        # ciphertext = m^e % n
        return pow(message, e, n)
    else:
        raise TypeError("Message must be a string or an integer")

if __name__ == "__main__":
    # Example usage
    sample_pub_key = (7, 3337)
    sample_msg = "Hello"
    print(f"Encrypting '{sample_msg}' with public key {sample_pub_key}")
    print(f"Ciphertext: {encrypt(sample_msg, sample_pub_key)}")
