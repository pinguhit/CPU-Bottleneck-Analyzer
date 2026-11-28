# ⚡ CPU Bottleneck Analyzer

**A cycle-level CPU pipeline simulator and performance analysis tool that identifies data dependencies, memory stalls, and execution bottlenecks from instruction traces.**

CPU Bottleneck Analyzer is a Python-based application that simulates instruction execution, tracks register dependencies, models instruction latency, and evaluates pipeline performance. It provides cycle-level insights into execution delays and helps identify whether performance is primarily limited by data dependencies or memory operations.

Built using Python and Streamlit, the application transforms raw instruction traces into an interactive performance analysis dashboard.

---

## 🚀 Features

### 1. Instruction Trace Parsing
- Accepts instruction traces through `.txt` file uploads.
- Parses instructions into structured representations containing:
  - Opcode
  - Destination register
  - Source registers
- Filters empty lines before simulation.

### 2. Instruction Latency Modeling

Implements an instruction latency model to simulate different execution times for different instruction types.

| Instruction | Latency (Cycles) |
|:---|:---:|
| ADD | 1 |
| SUB | 1 |
| MUL | 3 |
| DIV | 3 |
| LOAD | 5 |
| STORE | 5 |
| BRANCH | 2 |
| JUMP | 2 |

### 3. Pipeline Simulation
- Simulates instruction execution cycle by cycle.
- Tracks instruction issue and completion times.
- Maintains register readiness timestamps.
- Detects execution delays caused by register dependencies.
- Models memory-operation serialization.
- Generates an execution timeline for every instruction.

### 4. Hazard Detection

Analyzes different types of instruction dependencies and execution delays.

| Hazard | Description |
|:---|:---|
| RAW (Read After Write) | Tracks stalls when an instruction depends on a register that is not yet ready. |
| WAR (Write After Read) | Tracks potential write-after-read register conflicts. |
| WAW (Write After Write) | Tracks repeated writes to the same destination register. |
| Memory Stalls | Measures waiting time caused by serialized LOAD and STORE operations. |
| Branch Penalty | Currently reported as zero; branch penalty simulation is not implemented. |

### 5. Bottleneck Classification

The application classifies execution behavior based on accumulated RAW and memory stall cycles.

- **Memory Bound:** Memory stalls exceed RAW stalls.
- **Data Dependency:** RAW stalls exceed memory stalls.
- **Balanced / Compute Bound:** Both stall categories are equal.

### 6. Performance Metrics

The dashboard displays important execution metrics:

- Ideal Cycles
- Actual Cycles
- Execution Efficiency
- Identified Bottleneck
- RAW Stall Cycles
- Memory Stall Cycles
- Branch Penalty Cycles
- WAR Hazards
- WAW Hazards

### 7. Interactive Dashboard

Built with Streamlit, the interface provides:

- Dark, terminal-inspired UI.
- Instruction trace upload.
- Performance metric cards.
- Execution telemetry visualization.
- Instruction-level execution logs.
- Option to analyze a new instruction trace.

---

## 🏗️ System Architecture

The application follows a modular architecture, separating instruction parsing, pipeline simulation, hazard analysis, performance metrics, and bottleneck classification.

```mermaid
flowchart TD
    A["Instruction Trace (.txt)"] --> B["Instruction Parser"]
    B --> C["Structured Instructions"]
    C --> D["Pipeline Simulator"]
    D --> E["Execution Timeline"]
    D --> F["Hazard Detector"]
    E --> G["Performance Metrics"]
    F --> G
    F --> H["Bottleneck Detector"]
    G --> I["Streamlit Dashboard"]
    H --> I
    E --> I
```

### Core Components

| Module | Responsibility |
|:---|:---|
| `app.py` | Streamlit frontend and application orchestration |
| `instruction_parser.py` | Parses raw instruction traces into structured instructions |
| `pipeline_simulator.py` | Simulates instruction execution and tracks dependencies |
| `cycle_model.py` | Defines instruction execution latencies |
| `hazard_detector.py` | Extracts hazard and stall statistics |
| `metrics.py` | Calculates ideal cycles and execution efficiency |
| `bottleneck_detector.py` | Classifies the dominant execution bottleneck |

---

## ⚙️ Pipeline Simulation Methodology

The pipeline simulator maintains several internal structures to model instruction execution.

**1. Register Readiness Tracking**

A register readiness table maintains the cycle at which a destination register becomes available.

When an instruction reads a register, the simulator checks whether its result is ready. If not, the instruction is delayed until the dependency is resolved.

**2. Memory Readiness Tracking**

LOAD and STORE instructions share a memory readiness timestamp.

A new memory instruction waits until the previous memory operation completes, modeling serialized memory access.

**3. Instruction Scheduling**

For every instruction, the simulator calculates:

- Register readiness time
- Memory readiness time
- Final issue time
- Completion time
- Stall cycles

**4. Hazard Tracking**

The simulator maintains read and write histories to count WAR and WAW register conflicts.

**5. Execution Timeline**

Every instruction is recorded with its opcode, issue cycle, completion cycle, and stall duration.

This information is subsequently used by the dashboard to visualize execution behavior.

---

## 📊 Performance Analysis

The application provides two primary execution views.

### Telemetry

Displays instruction-level stall cycles through a line chart, helping identify where execution delays occur.

### Logs

Provides a detailed execution record containing:

```text
[0] ADD  | ISSUE:0 | COMPLETE:1 | STALL:0
[1] MUL  | ISSUE:1 | COMPLETE:4 | STALL:0
[2] ADD  | ISSUE:4 | COMPLETE:5 | STALL:2
```

*Illustrative format only; actual values depend on the instruction trace and simulation.*

---

## 🛠️ Tech Stack

| Technology | Purpose |
|:---|:---|
| Python | Core implementation and simulation logic |
| Streamlit | Interactive web dashboard |
| Pandas | Execution timeline data processing |
| HTML / CSS | Custom dashboard styling |

---

## 📦 Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip package manager

### 1. Clone the Repository

```bash
git clone https://github.com/pinguhit/CPU-Bottleneck-Analyzer.git
cd CPU-Bottleneck-Analyzer
```

### 2. Install Dependencies

```bash
pip install streamlit pandas
```

### 3. Run the Application

```bash
streamlit run app.py
```

The application will start locally. Open the URL displayed in your terminal (usually `http://localhost:8501`).

---

## 📝 Instruction Trace Format

The application accepts plain-text instruction traces (`.txt`).

Each instruction should follow this format:

```text
OPCODE DESTINATION SOURCE1 SOURCE2
```

Example:

```text
ADD R1 R2 R3
MUL R4 R1 R5
ADD R6 R4 R7
LOAD R1
ADD R2 R1 R3
STORE R2
```

Each line represents an instruction. Registers and operands are separated by whitespace.

The parser interprets the first token as the opcode, the second as the destination register, and the remaining tokens as source operands.

---

## 🔮 Future Improvements

Potential extensions to make the simulator more comprehensive:

- Implement branch prediction and branch misprediction penalties.
- Add forwarding and hazard resolution mechanisms.
- Introduce configurable pipeline stages.
- Support multiple execution units and out-of-order execution.
- Improve WAR and WAW detection using explicit dependency tracking.
- Add cache hierarchy and memory latency modeling.
- Introduce configurable instruction latencies.
- Provide cycle-by-cycle pipeline visualization.
- Support larger instruction sets and more complex instruction formats.
- Add comparative analysis across different pipeline configurations.

---

## 🎯 Project Objective

The primary objective of this project is to explore CPU execution behavior through instruction-level simulation and performance analysis.

By combining register dependency tracking, instruction latency modeling, memory serialization, and execution metrics, CPU Bottleneck Analyzer provides an accessible way to study how instruction dependencies and resource constraints influence overall execution time.

---

## 👨‍💻 Author

**Mahit Singh Saini**

GitHub: [@pinguhit](https://github.com/pinguhit)

**Repository:** [CPU Bottleneck Analyzer](https://github.com/pinguhit/CPU-Bottleneck-Analyzer)

---

⭐ If you find this project interesting, consider giving the repository a star!
