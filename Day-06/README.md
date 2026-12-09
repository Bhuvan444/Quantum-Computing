# Day 06 – Quantum Gates and Circuits: 25 Hands-on Challenges

**Date:** 09 December 2026

## Session overview

Day 6 was a task-based practical session reinforcing the quantum gates and circuits covered on Day 5, rather than the start of the next scheduled curriculum module (Python and Quantum Programming using Qiskit).

The session focused on constructing quantum circuits, predicting their behaviour, comparing measurement probabilities and understanding phase, interference and entanglement using OpenQASM 3.0 and IBM Quantum Composer.

## Hands-on practicals

All 25 task source files and their corresponding screenshots are included below. Probabilities are theoretical ideal computational-basis predictions derived from the saved circuits, not independently verified hardware-run statistics. Multi-qubit outcomes follow IBM's bit-string convention (q[0] on the right).

| No. | Task | Gate sequence | Ideal measurement probabilities | Key observation | Resources |
|---|---|---|---|---|---|
| 01 | Create a qubit, apply one gate and measure | H | 0 or 1 (50% each) | H prepares an equal superposition. | [Code](./task%2001.qasm) · [Screenshot](./Screenshots/task%2001.png) |
| 02 | Flip an initial zero to one | X | 1 (100%) | Pauli-X flips the computational basis state. | [Code](./task%2002.qasm) · [Screenshot](./Screenshots/task%2002.png) |
| 03 | Apply Z to \|0⟩ | Z | 0 (100%) | Z leaves \|0⟩ unchanged. | [Code](./task%2003.qasm) · [Screenshot](./Screenshots/task%2003.png) |
| 04 | Prepare \|1⟩ and apply Z | X → Z | 1 (100%) | The state becomes −\|1⟩; global phase does not change probabilities. | [Code](./task%2004.qasm) · [Screenshot](./Screenshots/task%2004.png) |
| 05 | Fair quantum coin | H | 0 or 1 (50% each) | Equal measurement probabilities. | [Code](./task%2005.qasm) · [Screenshot](./Screenshots/task%2005.png) |
| 06 | Apply Y to \|0⟩ and compare with X | Y | 1 (100%) | Y produces i\|1⟩, whereas X produces \|1⟩; here the difference is global phase. | [Code](./task%2006.qasm) · [Screenshot](./Screenshots/task%2006.png) |
| 07 | Apply H twice | H → H | 0 (100%) | H² = I; the second H reverses the first. | [Code](./task%2007.qasm) · [Screenshot](./Screenshots/task%2007.png) |
| 08 | Place Z between two H gates | H → Z → H | 1 (100%) | HZH = X; interference makes the phase change visible. | [Code](./task%2008.qasm) · [Screenshot](./Screenshots/task%2008.png) |
| 09 | Place S between two H gates | H → S → H | 0 or 1 (50% each) | A relative phase of π/2 gives equal probabilities after interference. | [Code](./task%2009.qasm) · [Screenshot](./Screenshots/task%2009.png) |
| 10 | Place T between two H gates | H → T → H | 0: 85.36%; 1: 14.64% | Relative phase π/4 yields cos²(π/8) and sin²(π/8). | [Code](./task%2010.qasm) · [Screenshot](./Screenshots/task%2010.png) |
| 11 | Prepare a biased quantum coin | RY(π/3) | 0: 75%; 1: 25% | Rotation controls the probability amplitudes. | [Code](./task%2011.qasm) · [Screenshot](./Screenshots/task%2011.png) |
| 12 | Create equal superposition without H | RY(π/2) | 0 or 1 (50% each) | A Y-axis rotation prepares the same state as H on \|0⟩. | [Code](./task%2012.qasm) · [Screenshot](./Screenshots/task%2012.png) |
| 13 | Flip using a rotation gate | RY(π) | 1 (100%) | A π rotation takes \|0⟩ to \|1⟩. | [Code](./task%2013.qasm) · [Screenshot](./Screenshots/task%2013.png) |
| 14 | Apply RX(π/2) to \|0⟩ | RX(π/2) | 0 or 1 (50% each) | The state is (\|0⟩ − i\|1⟩)/√2. | [Code](./task%2014.qasm) · [Screenshot](./Screenshots/task%2014.png) |
| 15 | Apply RZ to \|0⟩ | RZ(π/2) | 0 (100%) | Only a global phase e^(−iπ/4) is introduced. | [Code](./task%2015.qasm) · [Screenshot](./Screenshots/task%2015.png) |
| 16 | Two independent fair coins | H on q[0] and q[1] | 00, 01, 10, 11 (25% each) | The joint state is separable, not entangled. | [Code](./task%2016.qasm) · [Screenshot](./Screenshots/task%2016.png) |
| 17 | CNOT with control set to one | X on q[0] → CX | 11 (100%) | The target flips to one. | [Code](./task%2017.qasm) · [Screenshot](./Screenshots/task%2017.png) |
| 18 | CNOT with control initially zero | CX → X on q[0] | 01 (100%) | The target stays zero. The subsequent X changes only the control. | [Code](./task%2018.qasm) · [Screenshot](./Screenshots/task%2018.png) |
| 19 | Move a one from q[0] to q[1] | X on q[0] → SWAP | 10 (100%) | The two qubit states are exchanged. | [Code](./task%2019.qasm) · [Screenshot](./Screenshots/task%2019.png) |
| 20 | Apply CZ to the two-qubit \|11⟩ state | X on both → CZ | 11 (100%) | The state becomes −\|11⟩; this global phase is invisible to direct measurement. | [Code](./task%2020.qasm) · [Screenshot](./Screenshots/task%2020.png) |
| 21 | Prepare Bell state Φ⁺ | H → CX | 00 or 11 (50% each) | State: (\|00⟩ + \|11⟩)/√2. | [Code](./task%2021.qasm) · [Screenshot](./Screenshots/task%2021.png) |
| 22 | Prepare Bell state Φ⁻ | X → H → CX | 00 or 11 (50% each) | State: (\|00⟩ − \|11⟩)/√2; relative phase differs from Φ⁺. | [Code](./task%2022.qasm) · [Screenshot](./Screenshots/task%2022.png) |
| 23 | Prepare a Bell pair and undo entanglement | X → H → CX → CX → H → X | 00 (100%) | Reversing the preparation restores the initial state. | [Code](./task%2023.qasm) · [Screenshot](./Screenshots/task%2023.png) |
| 24 | Entangle three qubits (GHZ) | H on q[0] → CX(0,1) → CX(1,2) | 000 or 111 (50% each) | State: (\|000⟩ + \|111⟩)/√2. | [Code](./task%2024.qasm) · [Screenshot](./Screenshots/task%2024.png) |
| 25 | Uniform three-qubit superposition | H on all three qubits | 000–111 (12.5% each) | Eight equally probable outcomes; the state is separable. | [Code](./task%2025.qasm) · [Screenshot](./Screenshots/task%2025.png) |

## Key observations

- X and Y can produce identical measurement probabilities while differing in phase.
- Z, S, T and RZ can alter phase without changing direct computational-basis probabilities; interference can convert relative phase into observable probability differences.
- H followed by H restores the initial state, while H–Z–H behaves like X.
- Rotation gates allow precise control over amplitudes, including fair and biased quantum coins.
- CNOT flips the target only when its control is 1; SWAP exchanges two qubit states.
- Bell states Φ⁺ and Φ⁻ have identical computational-basis probabilities but different relative phases.
- GHZ entanglement differs from uniform independent superposition: the former has two correlated outcomes, while the latter has eight equally likely outcomes.
- Quantum gate operations are reversible before measurement.

## Source-code review notes

- Tasks 01–09 and 16–18 contain explicit measurement instructions. Tasks 10–15 and 19–25 prepare states without an explicit measurement instruction. To obtain classical readout from those circuits, append `c = measure q;` after the final gate. Their ideal probabilities above refer to what would be obtained if measured in the computational basis.
- Task 18 applies X to the control **after** CNOT; the target still remains zero as intended. If demonstrating CNOT with the control remaining zero throughout, omit that final X.
- Task 20 is interpreted as a two-qubit controlled-Z exercise on |11⟩, because CZ requires two qubits.
- Original practical source files and screenshots are preserved. Screenshot files are linked by their existing names; the images themselves were not independently inspected for this review.

## Selected circuit screenshots

### Phase interference (H–T–H)

![Task 10 – HTH circuit](./Screenshots/task%2010.png)

### Biased quantum coin

![Task 11 – 75/25 probability](./Screenshots/task%2011.png)

### Bell state

![Task 21 – Bell state](./Screenshots/task%2021.png)

### GHZ state

![Task 24 – GHZ state](./Screenshots/task%2024.png)

### Uniform superposition

![Task 25 – Three-qubit superposition](./Screenshots/task%2025.png)

## Tools

- IBM Quantum Composer
- OpenQASM 3.0

[Back to main README](../README.md)
