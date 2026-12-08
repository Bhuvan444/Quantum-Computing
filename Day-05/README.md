# Day 05 – Quantum Gates and Circuits

**Date:** 08 December 2026

## Concepts learned

- Quantum gate fundamentals and unitary operations
- Pauli-X, Y and Z; Hadamard, S and T gates
- CNOT, controlled-Z, SWAP and Toffoli gates
- Rotation gates (RX, RY, RZ) and controlled operations
- Quantum circuit composition, depth, gate count and reversible computing

## Hands-on practicals

Built 13 circuits using OpenQASM 3.0 for IBM Quantum Composer.

| No. | Practical | Source code | Expected ideal measurement |
|---|---|---|---|
| 1 | Pauli-X | [Code](./01_pauli_x.qasm) | 1 |
| 2 | Pauli-Y | [Code](./02_pauli_y.qasm) | 1 |
| 3 | Pauli-Z | [Code](./03_pauli_z.qasm) | 0 |
| 4 | Hadamard | [Code](./04_hadamard.qasm) | 0 or 1 |
| 5 | S gate | [Code](./05_s_gate.qasm) | 0 |
| 6 | T gate | [Code](./06_t_gate.qasm) | 0 |
| 7 | Three-qubit superposition | [Code](./07_superposition.qasm) | All eight outcomes, equally likely |
| 8 | CNOT | [Code](./08_cnot.qasm) | 11 |
| 9 | Bell state | [Code](./09_bell.qasm) | 00 or 11 |
| 10 | GHZ state | [Code](./10_ghz.qasm) | 000 or 111 |
| 11 | Controlled-H | [Code](./11_controlled_h.qasm) | 01 or 11 |
| 12 | Toffoli | [Code](./12_toffoli.qasm) | 111 |
| 13 | Circuit depth and gate count | [Code](./13_circuit_depth.qasm) | 011 or 111 |

## Key observations

- Hadamard gates create superposition from computational basis states.
- Applying Hadamard to three independent qubits in state 000 produces eight equally probable measurement outcomes.
- Hadamard and CNOT gates can prepare Bell and GHZ entangled states.
- Controlled gates act conditionally on the control qubits.
- Gate count and circuit depth are different: independent gates can share a layer.
- The circuit in practical 13 has four gates and four gate layers, excluding measurement.
- Z, S and T applied to the initial state |0⟩ leave it unchanged; these gates can change relative phase on superpositions.

Expected outcomes above are theoretical, not recorded hardware execution results. Bit strings use IBM's convention with q[0] on the right.

## Tools

- IBM Quantum Composer
- OpenQASM 3.0

[Back to main README](../README.md)
