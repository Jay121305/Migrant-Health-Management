# Kerala Migrant Digital Health Record Management System (DHRMS)

A comprehensive Digital Health Record Management System (DHRMS) for migrant workers in Kerala, India, providing secure, portable, and inclusive healthcare access while strengthening public health surveillance.

This project is a sophisticated web application designed to bridge the healthcare gap for migrant populations by providing a unified platform for workers, healthcare providers, and policymakers.

## ✨ Key Features

The application features a role-based architecture, providing a tailored experience for each user group.

### 🧑‍💼 For Migrant Workers
*   **Secure Digital Health ID:** Access a unique, portable health profile via a scannable QR code.
*   **Comprehensive Health Records:** View personal medical history, including prescriptions, immunizations, lab reports, allergies, and chronic conditions.
*   **AI-Powered Health Bot:** Get instant, multi-language health education on topics like nutrition, hygiene, and first aid, powered by the Google Gemini API.
*   **Telemedicine Portal:** Connect with licensed doctors for remote video consultations.
*   **Multi-language Support:** Access the application in various languages, including English, Malayalam, Hindi, and Bengali.

### 👩‍⚕️ For Healthcare Providers
*   **Instant Patient Access:** Quickly retrieve patient records by searching for their Health ID or scanning their QR code.
*   **Efficient Record Management:** View a patient's complete medical history and add new prescriptions, diagnoses, and reports in real-time.
*   **Seamless Patient Registration:** Easily register new migrant workers and instantly generate their unique Digital Health ID and QR code.

### 📈 For Policymakers
*   **Public Health Dashboard:** Monitor the health of the migrant population with an interactive dashboard displaying aggregated, anonymized data.
*   **AI-Powered Insights:** Leverage AI-generated summaries to identify key health trends, potential risks, and actionable recommendations.
*   **Data Visualization:** Track disease incidence, vaccination coverage, and occupational health hazards through interactive charts and maps.
*   **SDG Alignment:** View a clear breakdown of how the project contributes to the UN's Sustainable Development Goals.

## 💻 Technology Stack

*   **Frontend:** [React](https://reactjs.org/), [TypeScript](https://www.typescriptlang.org/)
*   **Styling:** [Tailwind CSS](https://tailwindcss.com/)
*   **AI & Machine Learning:** [Google Gemini API](https://ai.google.dev/) (`@google/genai`)
*   **Charting:** [Recharts](https://recharts.org/)
*   **Routing:** [React Router](https://reactrouter.com/)
*   **Icons:** [React Icons](https://react-icons.github.io/react-icons/)

## 🚀 Getting Started

This project is configured to run without a complex build setup, using modern browser features like import maps.

### Prerequisites
*   A modern web browser (e.g., Chrome, Firefox, Edge).
*   A simple local web server.
*   A Google Gemini API Key.

### Configuration
The AI-powered features (Health Bot, Dashboard Summary) require a Google Gemini API key. This key must be available as an environment variable named `API_KEY` in the environment where the application is served. The application's code is already set up to read this variable.

**Note:** You do not need to modify the source code to add the key. It must be provided to the local server's environment.

### Running Locally
1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Set up your API Key:**
    Ensure the `API_KEY` environment variable is set in your terminal session before starting the server.
    
    On macOS/Linux:
    ```bash
    export API_KEY="YOUR_GEMINI_API_KEY"
    ```
    On Windows (Command Prompt):
    ```bash
    set API_KEY="YOUR_GEMINI_API_KEY"
    ```

3.  **Serve the application:**
    The easiest way to run the project is with a simple static file server.

    *   **Using `serve` (Node.js required):**
        ```bash
        # Install serve globally if you haven't already
        npm install -g serve

        # Run the server from the project root
        serve .
        ```

    *   **Using Python:**
        ```bash
        # For Python 3
        python -m http.server

        # For Python 2
        python -m SimpleHTTPServer
        ```

4.  **Open the application:**
    Navigate to the local address provided by your server (e.g., `http://localhost:3000` or `http://localhost:8000`).

## 📂 Project Structure
```
.
├── components/         # Reusable React components (Card, Sidebar, etc.)
├── constants.ts        # Application-wide constants (e.g., languages)
├── context/            # React Context for global state management
├── data/               # Mock data for demonstration purposes
├── pages/              # Top-level page components for each route
├── public/             # Static assets like images and SVGs
├── services/           # Modules for interacting with APIs (Gemini) and local storage
├── types.ts            # TypeScript type definitions
├── App.tsx             # Main application component with routing logic
├── index.html          # The entry point HTML file
└── index.tsx           # React application entry point
```


