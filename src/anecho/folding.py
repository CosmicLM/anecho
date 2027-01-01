

# This function loops through each gate and repeats it, 
# folding the circuit to test its sensitivity to noise.


from qiskit import QuantumCircuit


def fold(qc, folding_val):
    
    new_qc = QuantumCircuit(qc.num_qubits)
    for gate in qc:
        
        new_qc.append(gate.operation, gate.qubits)
        
        for _ in range(folding_val):
            inv = gate.operation.inverse()
            new_qc.append(inv, gate.qubits)
            new_qc.append(gate.operation, gate.qubits)
            
    return new_qc

