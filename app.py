import streamlit as st
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quantum Gates Simulator", layout="centered")

st.title("⚛️ Quantum Gates Web Simulator")
st.write("Aplikasi sederhana simulasi quantum gates menggunakan Qiskit")

# Pilihan jumlah qubit
num_qubits = st.selectbox("Pilih jumlah qubit", [1, 2])

# Pilihan gate
gate = st.selectbox(
    "Pilih Quantum Gate",
    ["Hadamard (H)", "Pauli-X (X)", "Pauli-Y (Y)", "Pauli-Z (Z)", "CNOT"]
)

# Buat quantum circuit
qc = QuantumCircuit(num_qubits, num_qubits)

if gate == "Hadamard (H)":
    qc.h(0)

elif gate == "Pauli-X (X)":
    qc.x(0)

elif gate == "Pauli-Y (Y)":
    qc.y(0)

elif gate == "Pauli-Z (Z)":
    qc.z(0)

elif gate == "CNOT":
    if num_qubits < 2:
        st.warning("CNOT membutuhkan minimal 2 qubit")
    else:
        qc.h(0)
        qc.cx(0, 1)

# Measurement
qc.measure(range(num_qubits), range(num_qubits))

# Tampilkan circuit
st.subheader("Quantum Circuit")
st.pyplot(qc.draw(output="mpl"))

# Simulasi
backend = AerSimulator()
job = backend.run(qc, shots=1024)
result = job.result()
counts = result.get_counts()

# Tampilkan hasil
st.subheader("Hasil Pengukuran")
st.pyplot(plot_histogram(counts))
