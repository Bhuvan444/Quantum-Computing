# Day 05 – Quantum Gates and Circuits

**Date:** 08 December 2026

## Concepts learned

- Quantum gate fundamentals and unitary operations
- Pauli-X, Y and Z; Hadamard, S and T gates
- CNOT, controlled-Z, SWAP and Toffoli gates
- Rotation gates (RX, RY, RZ) and controlled operations
- Quantum circuit composition, depth, gate count and reversible computing

## Hands-on practicals

Built 13 circuits using OpenQASM 3.0 in IBM Quantum Composer. The screenshots show circuit inspection, probability distributions, statevectors and Q-sphere visualizations.

| No. | Practical | Source code | Ideal measurement probabilities | Screenshot |
|---|---|---|---|---|
| 1 | Pauli-X | [Code](./01_pauli_x.qasm) | 1 (100%) | [View](./screenshots/01_pauli_x.webp) |
| 2 | Pauli-Y | [Code](./02_pauli_y.qasm) | 1 (100%) | [View](./screenshots/02_pauli_y.webp) |
| 3 | Pauli-Z | [Code](./03_pauli_z.qasm) | 0 (100%) | [View](./screenshots/03_pauli_z.webp) |
| 4 | Hadamard | [Code](./04_hadamard.qasm) | 0 or 1 (50% each) | [View](./screenshots/04_hadamard.webp) |
| 5 | S gate | [Code](./05_s_gate.qasm) | 0 (100%) | [View](./screenshots/05_s_gate.webp) |
| 6 | T gate | [Code](./06_t_gate.qasm) | 0 (100%) | [View](./screenshots/06_t_gate.webp) |
| 7 | Three-qubit superposition | [Code](./07_superposition.qasm) | 000–111 (12.5% each) | [View](./screenshots/07_superposition.webp) |
| 8 | CNOT | [Code](./08_cnot.qasm) | 11 (100%) | [View](./screenshots/08_cnot.webp) |
| 9 | Bell state | [Code](./09_bell.qasm) | 00 or 11 (50% each) | [View](./screenshots/09_bell.webp) |
| 10 | GHZ state | [Code](./10_ghz.qasm) | 000 or 111 (50% each) | [View](./screenshots/10_ghz.webp) |
| 11 | Controlled-H | [Code](./11_controlled_h.qasm) | 01 or 11 (50% each) | [View](./screenshots/11_controlled_h.webp) |
| 12 | Toffoli | [Code](./12_toffoli.qasm) | 111 (100%) | [View](./screenshots/12_toffoli.webp) |
| 13 | Circuit depth and gate count | [Code](./13_circuit_depth.qasm) | 011 or 111 (50% each) | [View](./screenshots/13_circuit_depth.webp) |

## Key observations

- Hadamard gates create superposition from computational basis states.
- Applying Hadamard to three independent qubits in state 000 produces eight equally probable measurement outcomes.
- Hadamard and CNOT gates can prepare Bell and GHZ entangled states.
- Controlled gates act conditionally on the control qubits.
- Gate count and circuit depth are different: independent gates can share a layer.
- Practical 13 has four gates and four gate layers, excluding measurement; it prepares a product state with relative phase between 011 and 111, not an entangled state.
- Z, S and T applied to the initial state |0⟩ leave it unchanged; these gates can change relative phase on superpositions.

The screenshots show ideal Composer inspection results, not recorded hardware execution results. Bit strings use IBM's convention with q[0] on the right.

## Selected circuit screenshots

### Three-qubit superposition

![Three-qubit superposition](./screenshots/07_superposition.webp)

### Bell state

![Bell state](./screenshots/09_bell.webp)

### GHZ state

![GHZ state](./screenshots/10_ghz.webp)

### Toffoli gate

![Toffoli gate](./screenshots/12_toffoli.webp)

## Tools

- IBM Quantum Composer
- OpenQASM 3.0

[Back to main README](../README.md)
