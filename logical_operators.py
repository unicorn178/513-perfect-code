import qiskit
from qiskit.quantum_info import Statevector, Pauli
def logical_x(circuit = qiskit.QuantumCircuit(5)):
    circuit.x([0,1,2,3,4])

def logical_z(circuit = qiskit.QuantumCircuit(5)):
    circuit.z([0,1,2,3,4])

# i am not sure if this is correct
def logical_h(circuit = qiskit.QuantumCircuit(5)):
    circuit.h([0,1,2,3,4])
    circuit.swap(1,2)
    circuit.swap(3,4)