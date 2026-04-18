# VoiceAI - Local Agent Pro 🎙️⚖️

A high-performance, voice-controlled AI agent built for local execution. This agent combines local Speech-to-Text (STT) with a high-speed reasoning "Brain" to execute file operations, generate code, and summarize intelligence—all with safety-first human-in-the-loop confirmation.

---

## 🌟 5-Point Core Features

1. **🎙️ Compound Commands:** 
   The agent supports complex, multi-intent sentences. You can say: *"Create a python script for a calculator, save it as math.py, and then list my files."*
2. **🚦 Human-in-the-Loop:** 
   **Safety First.** Every file operation (creation, writing, deletion) stops at a UI confirmation queue. You can review, **edit the content/filename**, or skip actions before execution.
3. **🔋 Memory & Context:** 
   Maintains a persistent session history. The agent understands follow-up commands like *"Now summarize the file we just made"* or *"Delete it."*
4. **🛡️ Graceful Degradation:** 
   Robust error handling across the stack. Handles unintelligible audio, API timeouts, and unmapped intents by falling back to helpful general chat or clear error feedback.
5. **📊 Model Benchmarking:** 
   A dedicated performance dashboard comparing our stack (Whisper Tiny + Groq Llama 3.3) against alternatives to prove CPU optimization and latency efficiency.

---

## 🎁 Bonus Features

- **🔊 Local TTS (Text-to-Speech):** Integrated `pyttsx3` provides offline voice feedback after every action, allowing for a completely hands-free experience.
- **✨ Premium UI:** A modern glassmorphism dashboard built with Streamlit, featuring real-time pipeline metrics and animated system logs.
- **🔒 Sandboxed Output:** All file operations are strictly limited to the `/output` folder to protect your system files.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[User Audio] --> B[Whisper Tiny - Local]
    B --> C[Text Transcript]
    C --> D[Groq LLM Brain - Llama 3.3]
    D --> E[Memory State / History]
    E --> F[Structured Actions JSON]
    F --> G[Interactive UI Queue - Confirm/Edit]
    G -- User Execute --> H[Local Tools - /output]
    H --> I[Local TTS Voice Feedback]
```

---

## 📊 Model Benchmarks & Comparison

We use a **Hybrid Local-API** architecture to achieve near-instant response times on standard consumer hardware.

### 1. Speech-To-Text (Local Comparison)
| Model Size | Accuracy | Latency (10s Audio) | Memory Usage | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Whisper Tiny** | **Good** | **~0.8s (CPU)** | **~70MB** | **Current Default** |
| Whisper Base | Better | ~1.5s (CPU) | ~140MB | High-end Desktops |
| Whisper Small | Best | ~4.5s (CPU) | ~480MB | Dedicated GPUs |

### 2. Reasoning Brains (Throughput)
| Model | Provider | Throughput | Quality |
| :--- | :--- | :--- | :--- |
| **Llama 3.3 70B** | **Groq** | **~350 tokens/s** | **Exceptional (GPT-4 Class)** |
| Mixtral 8x7B | Groq | ~480 tokens/s | Good |
| Llama 3 8B | Local | ~15 tokens/s | Moderate (Local CPU) |

---

## 🏠 Hardware Workarounds & Optimizations

To ensure this agent runs smoothly on standard laptops without dedicated GPUs, several workarounds were implemented:

- **STT Optimization:** We use the `tiny` version of Whisper and forced `fp16=False` and `device="cpu"`. This prevents crashes on systems without CUDA support.
- **Hybrid "Brain":** Instead of running a heavy 70B parameter model locally (which would require 40GB+ of VRAM), we offload the reasoning layer to the **Groq API**. This provides GPT-4 class intelligence with milliseconds of latency even on low-end hardware.
- **Threaded TTS:** The voice engine runs in a dedicated background thread (`threading.Thread`), preventing the UI from freezing while the agent is "speaking."
- **Audio De-duplication:** Implemented a session-state hashing system to prevent the app from re-processing the same recording on every UI rerun.

---

## 🛠️ Quick Start

### 1. Configure Environment
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch UI
```bash
streamlit run app.py
```

---

Built with ❤️ by Antigravity Agent • Designed for High-Performance Local Interaction.