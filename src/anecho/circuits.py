from qiskit import QuantumCircuit
from qiskit_aer import AerProvider

def ghz(n_qubits):
    qc = QuantumCircuit(n_qubits)
    qc.h(0)
    qc.cx(0, 1)
    qc.cx(0, 2)
    qc.measure_all()
    return qc

provider = AerProvider()
