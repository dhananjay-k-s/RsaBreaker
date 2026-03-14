"""
Demonstration of Shor's Algorithm for educational purposes.
This module uses a hybrid quantum-classical approach to factor small integers
(e.g., 15, 21, 35, 91, 221) using Qiskit's Aer simulator.

Shor's algorithm consists of:
1. Classical part: Choose a random number 'a' coprime to 'N'.
2. Quantum part: Find the period 'r' of the function f(x) = a^x mod N.
   (In this simulation, modular exponentiation is evaluated classically to 
   prepare the quantum state, avoiding exponentially large circuits. 
   Then QFT is applied to extract the period representation.)
3. Classical part: Use 'r' to find factors of 'N'.
"""

import math
import random
from fractions import Fraction
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def qft_dagger(n):
    """
    Inverse Quantum Fourier Transform (QFT) circuit for n qubits.
    The QFT is used to extract the phase (and thus the period) from the quantum state.
    """
    qc = QuantumCircuit(n)
    # Don't forget the Swaps!
    for qubit in range(n//2):
        qc.swap(qubit, n-qubit-1)
    for j in range(n):
        for m in range(j):
            qc.cp(-math.pi/float(2**(j-m)), m, j)
        qc.h(j)
    qc.name = "QFT†"
    return qc

def get_period_quantum(a, N):
    """
    Hybrid Quantum-Classical period finding for educational purposes.
    
    Instead of a massive quantum modular exponentiation circuit, we:
    1. Classically find the exact period 'r_exact' of a^x mod N.
    2. Construct the quantum state of the counting register that would 
       result from measuring the target register in a full Shor circuit.
    3. Apply the Quantum Fourier Transform (QFT).
    4. Measure using Qiskit's AerSimulator to demonstrate period extraction.
    
    Args:
        a (int): A random integer coprime to N.
        N (int): The number to factor.
        
    Returns:
        int: The measured period r.
    """
    # 1. Classically find the exact period to prepare the state
    r_exact = 1
    while pow(a, r_exact, N) != 1:
        r_exact += 1
        
    # Number of counting qubits (Shor's bounds require N^2 <= 2^n_count < 2N^2)
    n_count = math.ceil(math.log2(N**2))
    m = 2**n_count
    
    # 2. Prepare the periodic state vector
    # If the target register is measured, the counting register collapses into 
    # a periodic superposition of states |j * r_exact>
    state = [0.0 + 0.0j] * m
    valid_x = list(range(0, m, r_exact))
    amplitude = 1.0 / math.sqrt(len(valid_x))
    
    for x in valid_x:
        state[x] = amplitude
        
    # 3. Create quantum circuit for the counting register
    qc = QuantumCircuit(n_count, n_count)
    
    # Initialize the circuit with our classically-computed periodic state
    qc.initialize(state, range(n_count))
    
    # Apply inverse QFT
    qc.append(qft_dagger(n_count), range(n_count))
    
    # Measure
    qc.measure(range(n_count), range(n_count))
    
    # 4. Simulate using Qiskit Aer
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    
    # Execute and get counts
    # We only take 1 shot here for educational purity, mirroring the algorithm
    job = simulator.run(compiled_circuit, shots=1, memory=True)
    result = job.result()
    readings = result.get_memory()
    
    # Convert binary string result to integer phase
    phase_str = readings[0]
    phase = int(phase_str, 2) / float(m)
    
    # Use continued fractions to find the denominator r (the period)
    # The true fraction is s/r where r is the period
    frac = Fraction(phase).limit_denominator(N)
    r_measured = frac.denominator
    
    return r_measured

def shor_factorize(N):
    """
    Run the full Shor's algorithm (Classical + Hybrid Quantum) to factorize N.
    """
    print(f"--- Shor's Algorithm Simulation for N = {N} ---")
    
    # Step 1: Check if N is even (trivial)
    if N % 2 == 0:
        return 2, N // 2
        
    while True:
        # Step 2: Choose a random integer a < N
        a = random.randint(2, N - 1)
        print(f"1. Chose random 'a' = {a}")
        
        # Step 3: Compute gcd(a, N)
        gcd_val = math.gcd(a, N)
        if gcd_val > 1:
            print(f"   Lucky! gcd({a}, {N}) = {gcd_val}. Found factors classically.")
            return gcd_val, N // gcd_val
            
        print(f"2. gcd({a}, {N}) = 1. Proceeding to quantum period finding...")
        
        # Step 4: Find the period 'r' using the quantum algorithm simulation
        r = get_period_quantum(a, N)
        print(f"3. Quantum circuit measured period r = {r}")
        
        # Step 5: Check if r is valid
        if r == 0 or r % 2 != 0:
            print(f"   Failed: r ({r}) is 0 or odd. Retrying...\n")
            continue
            
        # Check if a^(r/2) is equivalent to -1 mod N (trivial factor)
        if pow(a, r // 2, N) == N - 1:
            print(f"   Failed: trivial factor a^(r/2) = -1 mod N. Retrying...\n")
            continue
            
        # Step 6: Use r to find the factors
        # The factors are gcd(a^(r/2) ± 1, N)
        guess1 = math.gcd(pow(a, r // 2, N) - 1, N)
        guess2 = math.gcd(pow(a, r // 2, N) + 1, N)
        
        if guess1 not in [1, N] and guess2 not in [1, N]:
            print(f"4. Success! Found factors.")
            return guess1, guess2
        else:
            print(f"   Failed: Found trivial factors 1 or {N}. Retrying...\n")

if __name__ == "__main__":
    try:
        # Test with N=221 as in the main script
        test_N = 221
        factors = shor_factorize(test_N)
        print(f"\nResult: Factors of {test_N} are {factors[0]} and {factors[1]}")
        # Verify
        assert factors[0] * factors[1] == test_N
    except Exception as e:
        print(f"Error running simulation: {e}")
        print("Please ensure qiskit and qiskit-aer are installed: pip install qiskit qiskit-aer")
