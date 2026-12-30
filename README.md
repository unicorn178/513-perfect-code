# The [5,1,3] Perfect Quantum Error Correcting Code in Qiskit

A Qiskit implementation of the $[5,1,3]$ "perfect" quantum error correcting code, built for the **Qiskit Fall Fest 2026 Hackathon**. The project walks through how the code encodes one logical qubit into five physical qubits, how stabilizer measurements detect single-qubit errors, and what happens when the code is pushed past its limits.

I would like to give credit to my hackathon teammates (Github IDs appledonut-dev and KJ54d87).

## Background

Quantum error correcting codes are written in $[n, k, d]$ notation:

| Symbol | Meaning | In this code |
|--------|---------|--------------|
| $n$ | physical qubits used | 5 |
| $k$ | logical qubits encoded | 1 |
| $d$ | code distance (minimum number of Pauli operators needed to turn one codeword into another) | 3 |

A distance of 3 means the code can correct any single-qubit error ($X$, $Z$, or both). It is called *perfect* because it meets the quantum Hamming bound with equality: the 15 possible single-qubit errors, plus the no-error case, use up all 16 syndromes that four stabilizer measurements can produce.

The code is defined by four stabilizer generators, which are cyclic shifts of one another:

```
S0 = I X Z Z X
S1 = X Z Z X I
S2 = Z Z X I X
S3 = Z X I X Z
```

(`perfect_statevector.py` checks these generators directly against the encoded state.) A valid codeword is a $+1$ eigenstate of every stabilizer. If an error flips the sign of some of them, the pattern of flipped stabilizers (the *syndrome*) points to which qubit was hit and by which Pauli.

## What is in this repository

| File | Purpose |
|------|---------|
| `perfect.ipynb` | Main walkthrough. Explains the notation and stabilizers, prepares logical $\lvert 0 \rangle$, injects an error, runs the syndrome-extraction circuit on the Aer simulator, and includes an extension on two simultaneous errors. |
| `perfect_statevector.py` | Builds logical $\lvert 0 \rangle$ from $\lvert 00000 \rangle$ using gates instead of using the Statevector method and verifies the stabilizer expectation values on the resulting statevector. |
| `logical_operators.py` | Logical gate helpers ($X$, $Z$, Hadamard). **Incomplete**; see the to-do list. |
| `requirements.txt` | Python dependencies. |

Because the project was written for a hackathon, most of the error-detection logic lives in the notebook, while the standalone scripts cover the parts of the code that the notebook does not.

### How syndrome extraction works

Each stabilizer is measured with its own ancilla qubit. The ancilla is put in superposition with a Hadamard, used as the control for a controlled-X or controlled-Z on each qubit the stabilizer acts on, and then hit with a second Hadamard before measurement. Phase kickback moves the stabilizer's eigenvalue onto the ancilla, so the data qubits are never measured directly and the encoded state is not collapsed. An ancilla reading of `0` means the stabilizer is unchanged; `1` means its sign was flipped. The four ancilla bits together form the syndrome, and the notebook includes a table mapping each of the 16 syndromes to its error.

## Getting started

Python 3.10 or newer is required (the notebook uses `match` statements).

```bash
git clone https://github.com/unicorn178/513-perfect-code.git
cd 513-perfect-code

python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then either open the notebook:

```bash
jupyter notebook perfect.ipynb
```

or run the standalone script, which prints the encoded statevector and the expectation value of each stabilizer:

```bash
python perfect_statevector.py
```

The notebook was developed on Python 3.13.

## To-do / known limitations

This is a hackathon project and several parts are unfinished. In rough priority order:

- [ ] **`logical_operators.py` is incomplete and needs further work.**
  - [ ] The logical Hadamard (`logical_h`) is unverified. It applies $H$ to all five qubits followed by two swaps, and the source comment itself says it may not be correct. It needs to be checked against the stabilizer group and the logical $X$/ $Z$ operators.
  - [ ] Logical $X$ and $Z$ (`X` or `Z` on all five qubits) have not been tested against the encoded states.
  - [ ] The functions use a mutable default argument (`circuit = qiskit.QuantumCircuit(5)`), so every call without an argument modifies the same shared circuit. They should require a circuit, or default to `None` and create a new one.
  - [ ] Unused imports (`Statevector`, `Pauli`) should be removed or put to use in tests.
- [ ] **Error correction is only half implemented.** The notebook detects errors and explains the syndrome lookup table, but does not yet apply the corrective gate conditioned on the syndrome and then re-check that the state is restored.
- [ ] **Encoding is limited to logical $\lvert 0 \rangle$.** The notebook initializes the state from a hard-coded amplitude vector; adding an encoding circuit for logical $\lvert 1 \rangle$ and for arbitrary logical states would make the code reusable. 
- [ ] **No tests.** A small `pytest` suite should check stabilizer eigenvalues, logical operator action, and the syndrome table.
- [ ] **No noise model.** All errors are injected by hand. Using Aer's noise models would allow measuring the logical error rate against the physical one.
- [ ] **Two-error case.** The notebook shows that two errors produce a syndrome that matches neither error, so the code detects the problem but cannot correct it. A fuller analysis of which multi-qubit errors alias to which syndromes is still open.
- [ ] **Cleanup.** Logic duplicated between the script and notebook should be consolidated into a shared module.

## References

- Error Correction Zoo, "[[5,1,3]] Five-qubit perfect code," 1996. [errorcorrectionzoo.org/c/stab_5_1_3](https://errorcorrectionzoo.org/c/stab_5_1_3)
- Nielsen and Chuang, *Quantum Computation and Quantum Information*, Ch. 10.
- [Qiskit documentation](https://docs.quantum.ibm.com/)

## License

Released under the terms of the [LICENSE](LICENSE) file in this repository.
