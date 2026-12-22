import qiskit
import sympy
from qiskit.quantum_info import Statevector, Pauli

circuit = qiskit.QuantumCircuit(5)

# initialize logical 0 from initial state of all 0s
circuit.h([0,1,2,3])

circuit.z([0, 3])

circuit.cz(0,2)
circuit.cz(1,2)
circuit.cz(1,3)

for i in range(4):
    circuit.cx(i, 4)

sv = Statevector(circuit)
print(sv)

# verify stabilizers act as intended on state vector
stabilizers = [
    "IXZZX",
    "XZZXI",
    "ZZXIX",
    "ZXIXZ"
]

for i, stabilizer in enumerate(stabilizers):
    expectation = sv.expectation_value(Pauli(stabilizer))
    print(f"S{i}: {expectation.real}")