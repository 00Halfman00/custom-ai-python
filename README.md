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

### 1. GCP Project & Billing Configuration

Before running the scripts, you must ensure your environment is ready:

1.  **Create a Project ID file:** 
    The scripts expect a file named `project_id.txt` in your home directory (`~/project_id.txt`) containing your target Google Cloud Project ID.
    ```bash
    echo "your-project-id" > ~/project_id.txt
    ```

2.  **Enable Required APIs:**
    SPARKY-85 requires the following Google Cloud services to be enabled:
    - **Vertex AI API:** `aiplatform.googleapis.com`
    - **Cloud Billing API:** `cloudbilling.googleapis.com`

    You can enable these via the Google Cloud Console or by running:
    ```bash
    gcloud services enable aiplatform.googleapis.com cloudbilling.googleapis.com
    ```

### 2. Run Setup Scripts

1. **Initialize the GCP Project:**
   The `init.sh` script will verify your project and attempt to link it to an active billing account.
   ```bash
   bash init.sh
   ```

2. **Configure the Environment:**
   Source the `set_environment.sh` script to set up necessary environment variables and create a local `.env` file.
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

## 🎨 Customization

You can easily transform SPARKY-85 into your own custom AI companion.

### 1. Change the Personality
Modify the `INSTRUCTIONS` constant in `character.py` to give your AI a new name, background, and speech patterns.

### 2. Change the Mascot Images
The project includes a specialized script to generate pixel-perfect, consistent animation frames using **Imagen 3 Inpainting**.

1.  **Open `generate_mascot.py`.**
2.  **Update the `base_prompt`** with a description of your new character (e.g., "A futuristic sleek android" or "A friendly floating orb").
3.  **Update the `edit_prompt`** to describe how the mouth area should change when talking.
4.  **Run the script:**
    ```bash
    uv run generate_mascot.py
    ```
    This will automatically overwrite `static/images/char-mouth-closed.png` and `static/images/char-mouth-open.png` with perfectly aligned images.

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
