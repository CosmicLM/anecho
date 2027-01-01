import pytest
from anecho import circuits

def test_ghz_builder():
    n_qubits = 3
    qc = circuits.ghz(n_qubits)
    
    assert qc.num_qubits == n_qubits
    
    assert qc.count_ops().get("h", 0 ) == 1 #Verifies the 1 Hadamard gates
    assert qc.count_ops().get("cx", 0) == 2 #Verifies the 2 CNOT gates
    
    