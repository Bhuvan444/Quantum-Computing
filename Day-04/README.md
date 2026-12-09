# Day 04 – Qubits, Superposition and Entanglement

[Module 4 notes](Module4_Qubits_Superposition_Entanglement.pdf) · [How to Create a Qubit from an Atom](Qubit_from_an_Atom.pdf)

The atom guide follows a rubidium-87 atom through selection, cooling and trapping. Two internal states encode the qubit. Controlled pulses manipulate its state before readout.

## IBM Quantum Composer practicals

Open each OpenQASM 3 circuit in Composer. Inspect the state before measurement to see relative phases.

| No. | Circuit | What to check |
|---|---|---|
| 1 | [Single-qubit states](01_single_qubit.qasm) | Compare the five preparations. The three equatorial states give equal probabilities in the computational basis. |
| 2 | [Bloch sphere](02_bloch_sphere.qasm) | The Y rotation sets P(1) to 0.25. The Z rotation changes the relative phase. |
| 3 | [Two-qubit entanglement](../Day-05/09_bell.qasm) | The Bell pair gives 00 or 11 with equal probability. |
| 4 | [Four Bell states](04_bell_states.qasm) | Toggle the two initial X gates to compare even or odd parity and the relative sign. |
| 5 | [GHZ state](../Day-05/10_ghz.qasm) | Only 000 and 111 occur in the ideal circuit. |
| 6 | [Quantum teleportation](06_teleportation.qasm) | After the inverse rotation, Bob’s single recorded bit is always 0 in the ideal simulation. |
