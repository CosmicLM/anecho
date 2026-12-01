from qiskit import QuantumCircuit
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(0, 2)
qc.measure_all()

backend = Aer.get_backend("qasm_simulator")