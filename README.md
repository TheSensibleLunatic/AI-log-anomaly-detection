# AI-Powered Log Anomaly Detection System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow"/>
  <img src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white" alt="Keras"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
</p>

<p align="center">
  An unsupervised deep learning system to monitor real-time log streams and detect anomalies that could indicate system failures.
</p>

---

## 💡 The Problem Statement

Modern software systems generate millions of log messages every minute—status updates, user actions, error warnings, etc. When a critical bug occurs or a server is about to crash, the warning signs are hidden within this massive flood of text. It's impossible for a human to watch it in real-time. By the time an engineer finds the root cause, the system might already be down, costing the company money and damaging its reputation. This reactive approach to system monitoring is inefficient and risky.

## 🚀 The Solution: A Technical Deep-Dive

This project implements an **AI-Powered Log Anomaly Detection** system to proactively identify system issues. Instead of relying on predefined rules, this system uses **unsupervised learning** to learn the "normal" patterns within log data and flag any deviations.

The core of the system is a **Long Short-Term Memory (LSTM) Autoencoder**, a type of recurrent neural network ideal for sequential data like logs. The architecture is built with TensorFlow and Keras.

1.  **Log Parsing & Vectorization:** Raw log messages are first parsed to extract structured information. Then, each log entry is converted into a numerical vector. This involves creating a vocabulary of words (tokens) from the log data and representing each log as a sequence of integer indices.
2.  **Model Architecture (LSTM Autoencoder):**
    -   The **Encoder** part of the model is an LSTM layer that reads the sequence of log vectors and compresses it into a single, dense vector representation (the "thought vector"). This vector captures the learned essence of a normal log sequence.
    -   The **Decoder** is another LSTM layer that attempts to reconstruct the original log sequence solely from this compressed thought vector.
3.  **Training (Unsupervised):** The model is trained exclusively on a large dataset of *normal* log data. Its goal is to minimize the **reconstruction error**—the difference between the original input log and the log it reconstructs. After training, the model becomes highly proficient at reconstructing normal logs but struggles significantly when it encounters a log pattern it has never seen before (an anomaly).
4.  **Real-Time Anomaly Detection:** In production, new logs are fed through the trained model. If the reconstruction error for a log is above a statistically determined threshold, the system flags it as an **anomaly** and triggers an alert. This allows engineers to investigate potential issues before they escalate into system-wide failures.

## 🛠️ Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Data Processing:** Pandas, Scikit-learn
- **API Framework:** Flask
- **Core Concepts:** Unsupervised Learning, Anomaly Detection, LSTMs, Autoencoders, Time-Series Analysis

## ⚙️ Getting Started

### Prerequisites

Ensure you have Python 3.8+ and pip installed.

```bash
pip install -r requirements.txt
```

### Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/[YourUsername]/ai-log-anomaly-detection.git
    ```
2.  **Navigate to the project directory and install dependencies.**
3.  **Train the model:**
    ```bash
    python src/train_model.py
    ```
4.  **Run the monitoring API:**
    ```bash
    python src/app.py
    ```

## 📜 License

This project is licensed under the MIT License - see the `LICENSE` file for details.
