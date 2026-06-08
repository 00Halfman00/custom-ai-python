# SPARKY-85: A Google ADK-Powered Retro Companion

SPARKY-85 (Serial Processing And Retro-Kinetic Yield) is an interactive, high-tech robot trapped in 1985. This project demonstrates how to build a stateful, tool-equipped AI agent using the **Google Agent Development Kit (ADK)** and **Flask**.

## 🤖 Meet SPARKY-85

SPARKY-85 is your radical companion from the 80s! He's obsessed with "Input," synthesizers, and walkmans. His personality is a mix of a helpful servant and an easily excited 80s teenager.

- **Robotic Personality:** Expect *Bleeps*, *Whirrs*, and occasional robotic stutters.
- **Retro Logic:** He refers to his brain as "magnetic tape" and memories as "floppy disks."
- **Search Capable:** Equipped with Google Search to keep his 1985 "CRT monitors" updated with modern information.

## 🚀 Features

- **Google ADK Integration:** Built on the latest Google Agent Development Kit for modular agent design.
- **Stateful Conversations:** Uses `InMemorySessionService` to maintain context across chat interactions.
- **Animated Web UI:** A simple, interactive interface where SPARKY-85's mouth moves as he "speaks."
- **Automated GCP Setup:** Includes scripts to handle project creation, billing enablement, and environment configuration.

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **AI Framework:** [Google Agent Development Kit (ADK)](https://github.com/google/adk)
- **Model:** `gemini-2.5-flash-lite`
- **Environment Management:** `uv`
- **Frontend:** HTML5, CSS3, JavaScript

## 📋 Prerequisites

- A **Google Cloud Platform (GCP)** account.
- [gcloud CLI](https://cloud.google.com/sdk/docs/install) installed and authenticated (`gcloud auth login`).
- [uv](https://github.com/astral-sh/uv) installed for Python package management.

## 🔧 Setup & Installation

1. **Initialize the GCP Project:**
   The `init.sh` script will help you find an existing project or create a new one, then enable billing.
   ```bash
   bash init.sh
   ```

2. **Configure the Environment:**
   Source the `set_environment.sh` script to set up necessary environment variables and create a `.env` file.
   ```bash
   source set_environment.sh
   ```

3. **Install Dependencies:**
   (Handled by `init.sh`, but can be run manually)
   ```bash
   uv sync
   ```

## 🎮 Running the Application

Start the Flask server:
```bash
uv run app.py
```

Once running, visit `http://127.0.0.1:5000` in your browser to start chatting with SPARKY-85!

## 📂 Project Structure

- `app.py`: The main Flask application and ADK runner integration.
- `character.py`: Defines SPARKY-85's instructions, model configuration, and tools.
- `init.sh`: Interactive script for GCP project setup and billing.
- `set_environment.sh`: Exports GCP variables and generates the `.env` file.
- `static/`: Frontend assets (images, CSS, JS).
- `templates/`: HTML templates.
- `billing-enablement.py`: Helper script to programmatically enable billing for the project.

---
*Stay radical, citizen!* 📼✨
