import qiskit
from qiskit.quantum_info import Statevector, Pauli

circuit = qiskit.QuantumCircuit(5)

# initialize logical 0 from initial state of all 0s
def initialize(circuit = qiskit.QuantumCircuit(5)):
    circuit.h([0,1,2,3])

    circuit.z([0, 3])

    circuit.cz(0,2)
    circuit.cz(1,2)
    circuit.cz(1,3)

    for i in range(4):
        circuit.cx(i, 4)

# verify stabilizers act as intended on state vector
circuit = qiskit.QuantumCircuit(5)
initialize(circuit)
sv = Statevector(circuit)
print(sv)

stabilizers = [
    "IXZZX",
    "XZZXI",
    "ZZXIX",
    "ZXIXZ"
]

for i, stabilizer in enumerate(stabilizers):
    expectation = sv.expectation_value(Pauli(stabilizer))
    print(f"S{i}: {expectation.real}")