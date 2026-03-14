# Quantum RSA Breaker – Demonstrating Quantum Attacks on RSA and Post-Quantum Cryptography

## Project Overview
The **Quantum RSA Breaker** project is an educational demonstration of the vulnerability of traditional RSA encryption to quantum computers. It simulates the extraction of RSA private keys using a hybrid quantum-classical simulation of Shor's Algorithm via Qiskit. To contrast this vulnerability, the project also demonstrates ML-KEM (formerly Kyber), a post-quantum cryptographic key encapsulation mechanism that remains secure against this exact quantum attack model.

## Key Concepts Covered
* **RSA Cryptography**: A widely-used public-key cryptosystem whose security relies on the practical difficulty of factoring the product of two large prime numbers.
* **Integer Factorization**: The mathematical problem of decomposing a composite number into its prime divisors.
* **Shor's Algorithm**: A quantum algorithm that solves the integer factorization problem in polynomial time, exponentially faster than the best-known classical algorithms.
* **Quantum Period Finding**: The core quantum subroutine in Shor's algorithm that evaluates the period of a modular exponential function using the Quantum Fourier Transform (QFT).
* **Post-Quantum Cryptography (PQC)**: Cryptographic algorithms designed to be secure against both classical and quantum computers.
* **ML-KEM / Kyber**: A post-quantum key encapsulation mechanism standardized by NIST.
* **Module Learning With Errors (MLWE)**: The hard mathematical lattice problem underlying ML-KEM, which relies on solving systems of linear equations with intentionally added noise.

## Project Structure
```text
RsaBreaker/
│
├── main.py
├── rsa_demo/
│   ├── rsa_keygen.py
│   ├── rsa_encrypt.py
│   └── rsa_decrypt.py
│
├── shor_attack/
│   └── shor_simulation.py
│
└── mlkem_demo/
    └── mlkem_test.py
```

### Module Breakdown
* `main.py`: The entry point script that runs the end-to-end demonstration, linking the RSA generation, quantum attack, and ML-KEM comparison.
* `rsa_demo/`: Contains the fundamental classical RSA implementation.
  * `rsa_keygen.py`: Generates the public/private key pairs using the Extended Euclidean Algorithm.
  * `rsa_encrypt.py`: Handles message encryption using the public key.
  * `rsa_decrypt.py`: Handles ciphertext decryption using the private key.
* `shor_attack/shor_simulation.py`: Implements the hybrid quantum-classical simulation of Shor's algorithm using Qiskit Aer to extract factors from the RSA modulus.
* `mlkem_demo/mlkem_test.py`: Demonstrates secure key encapsulation and decapsulation using the `pqcrypto` library.

## High-Level Flow of the Project
This project pipelines the perspective of an attacker ("Eve") intercepting communications between Alice and Bob.

1. **Step 1** – Generate targeted RSA keys using small prime numbers.
2. **Step 2** – Encrypt a plaintext message using the RSA public key.
3. **Step 3** – Run Shor's algorithm simulation on the public modulus to find its prime factors.
4. **Step 4** – Recover the exact private key using the extracted primes.
5. **Step 5** – Decrypt the intercepted ciphertext message as the attacker.
6. **Step 6** – Demonstrate a secure ML-KEM post-quantum key exchange.
7. **Step 7** – Explain the mathematical theory of why Shor's algorithm fails against ML-KEM.

### Flow Diagram
```text
  [Alice]                                    [Eve]
   |                                           |
   |--(1) Public Key (e, N)------------------->|
   |                                           |
[Bob]                                          |
   |                                           |
   |--(2) Ciphertext = m^e mod N-------------->|
                                               |
                                               |--(3) Shor's Algorithm on N
                                               |      Finds period 'r'
                                               |      Computes p, q
                                               |
                                               |--(4) Recalculate Private Key
                                               |      d = e^-1 mod (p-1)(q-1)
                                               |
                                               |--(5) Decrypt Message
                                                      m = c^d mod N
```

## Requirements

**Python version:** Python 3.11+

**Required libraries:**
* `qiskit`
* `qiskit-aer`
* `pqcrypto`
* `matplotlib` (optional, for visualization)

### Installation Instructions
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Running the Project
Once the dependencies are installed, you can simply run the main demonstration script:

```bash
python main.py
```

**Expected Output Sections:**
1. **RSA Key Generation**: Displays the chosen primes, public key `(e, N)`, and private key `(d, N)`.
2. **RSA Encryption**: Prints the original message alongside the resulting ciphertext.
3. **Shor Attack**: Displays the simulation logs, the chosen random coprime `a`, and the resulting period `r` derived sequentially from the simulated quantum circuit.
4. **Recovery & Decryption**: Outputs Eve's successfully recovered private key and the decrypted plaintext message.
5. **ML-KEM Key Exchange**: Transitions into the Kyber demonstration highlighting successful encapsulation and decapsulation, contrasting the vulnerability of RSA.

## Example Parameters Used
In this simulator, we utilize small prime limits due to hardware constraints on classical systems simulating quantum effects:

* `p = 31`
* `q = 37`
* `N = 1147`

Simulating a full Shor's modular exponentiation circuit requires $O(n^3)$ quantum gates and roughly $3n$ qubits. Simulating anything larger than $N = 2000$ begins to strain typical laptop RAM capacity, which is why instructional hybrid approaches with small numbers are adopted to prove the algorithmic concept rather than execution scale.

## Limitations
* **Scale Constraints**: Real-world RSA keys are 2048 to 4096 bits. The primes used here are intentionally diminutive.
* **Classical Simulation**: Emulating complex quantum vector states on a purely classical processor scales exponentially in memory.
* **Proof of Concept**: This repository demonstrates the underlying quantum mathematics and attack principles rather than serving as an optimized cryptanalysis tool.

## Future Improvements
* Add plotting features using `matplotlib` to visualize the actual quantum circuit gates.
* Generate histograms of the QFT measurement results to highlight phase probability amplifications.
* Implement performance benchmarking to graph runtime versus modulus size $N$.
* Support localized massive simulation endpoints or delegate API requests to IBM Quantum Hardware.

## License
MIT License.
