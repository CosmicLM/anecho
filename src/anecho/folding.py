

from qiskit import QuantumCircuit



def fold(qc, lambda_val):
    
    new_qc = QuantumCircuit(qc.num_qubits)
    for gate in qc:
        #This Folding applies to X and H because both are reversible
        #But won't work for non-reversible gates like S or T.
        for _ in range(lambda_val):
            inv = gate.operation.inverse()
            new_qc.append(inv, gate.qubits)
            
    return new_qc