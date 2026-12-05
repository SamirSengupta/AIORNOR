# AIORNOR - AI or Not?

AIORNOR is an advanced AI detection tool designed to analyze text and determine whether it was likely written by a human or an artificial intelligence. By leveraging a GPT-2 based model to calculate perplexity, AIORNOR provides a 4-tier classification system to give you nuanced insights into the origin of your text.

## Features

-   **Deep Perplexity Analysis**: Uses a pre-trained GPT-2 model to evaluate text complexity and predictability.
-   **4-Tier Classification System**:
    -   **AI Generated**: Very low perplexity, indicating highly predictable patterns.
    -   **Minimal AI**: Low perplexity, structured and fairly predictable.
    -   **Partial AI / Human**: Mixed complexity, could be edited AI or straightforward human writing.
    -   **Human Written**: High complexity and burstiness, likely natural human writing.
-   **Modern "Nebula" Theme UI**: A sleek, dark-mode interface built with React and Vite for a premium user experience.
-   **Real-time Analysis**: Get instant feedback on your text.

## Tech Stack

-   **Backend**: Python, Flask, HuggingFace Transformers, PyTorch
-   **Frontend**: React, Vite, CSS Modules
-   **Model**: GPT-2 (Generative Pre-trained Transformer 2)

## Prerequisites

Before running the application, ensure you have the following installed:

-   **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
-   **Node.js & npm**: [Download Node.js](https://nodejs.org/)

## Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/SamirSengupta/AIORNOR.git
    cd AIORNOR
    ```

2.  **Backend Setup**
    Navigate to the `backend` directory and install the required Python packages.
    ```bash
    cd backend
    pip install -r requirements.txt
    cd ..
    ```

3.  **Frontend Setup**
    Navigate to the `frontend` directory and install the required Node.js packages.
    ```bash
    cd frontend
    npm install
    cd ..
    ```

## Usage

### One-Click Start (Windows)
You can easily start both the backend and frontend servers using the provided batch script:
1.  Double-click `run_app.bat` in the root directory.
2.  The backend will start on `http://localhost:5000`.
3.  The frontend will start on `http://localhost:5173` (or the next available port).

### Manual Start

**1. Start the Backend**
Open a terminal in the root directory:
```bash
cd backend
python app.py
```
*Note: The first run may take a moment to download the GPT-2 model.*

**2. Start the Frontend**
Open a new terminal in the root directory:
```bash
cd frontend
npm run dev
```

## Project Structure

```
AIORNOR/
├── backend/            # Flask backend application
│   ├── app.py          # Main application logic and API endpoints
│   └── requirements.txt # Python dependencies
├── frontend/           # React frontend application
│   ├── src/            # Source code for React components
│   └── package.json    # Node.js dependencies
└── run_app.bat         # Windows batch script to run the app
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

Project write-up: https://www.samcodeman.com/work/aiornor
