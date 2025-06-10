# 🤖 AI Interview Coach Pro

A sophisticated, feature-rich AI-powered web application designed to help users prepare for job interviews. This app provides a stateful, conversational mock interview experience with advanced features like context-aware question generation from job descriptions (RAG), AI-powered critiques, dynamic personas, and real-time cost tracking.

The project was built as a comprehensive exercise in modern AI application development, from initial concept and prompt engineering to resilient architecture and professional cloud deployment on Google Cloud Platform.

---

## 🚀 Live Demo

**You can access the live, deployed application here:**

### [https://ai-coach-app-625997944528.us-central1.run.app/](https://ai-coach-app-625997944528.us-central1.run.app/)

---

## ✨ Key Features

* **Conversational Chat Interface:** Engage in a back-and-forth mock interview with a stateful AI that remembers the context of your conversation.
* **Dynamic Personas & Difficulty:** Customize the interview by choosing from different interviewer personalities (e.g., Friendly, Strict) and question difficulties (Easy, Medium, Hard).
* **RAG-Powered Context:** Upload a job description (`.txt`) to receive questions and advice tailored directly to the role you're applying for (Retrieval-Augmented Generation).
* **AI Meta-Analysis:**
    * **LLM as a Judge:** Get a second AI's opinion to critique the quality and relevance of the interviewer's questions.
    * **Evaluation Guidelines:** Generate a hiring manager's rubric for any given question to understand what constitutes a poor, good, or excellent answer.
* **Advanced Controls & Cost Tracking (for OpenAI):**
    * Fine-tune AI responses with expert settings like `Top P` and `Frequency/Presence Penalty`.
    * Monitor your spending with real-time cost calculation for each API call and the total session.
* **Multi-LLM Support:** Seamlessly switch between OpenAI (`GPT-3.5-Turbo`) and Google Gemini (`Gemini 1.5 Pro`) models.

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **AI/LLM Providers:** OpenAI API, Google Gemini API
* **Core Python Libraries:** `openai`, `google-generativeai`, `streamlit`, `tenacity`
* **Containerization:** Docker
* **Cloud Deployment:** Google Cloud Run, Google Artifact Registry

---

## ⚙️ Getting Started (Running Locally)

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

* Python 3.9+
* Git
* Docker Desktop (must be running)
* API keys for OpenAI and Google AI Platform.

### Local Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Keys:**
    * Create a file named `.env` in the root of the project.
    * Add your API keys to the `.env` file like this:
        ```
        OPENAI_API_KEY="sk-..."
        GOOGLE_API_KEY="AIza..."
        ```

5.  **Run the application:**
    ```bash
    streamlit run app.py
    ```
    Your browser should open a new tab with the running application.

---

## ☁️ Deployment

This application was successfully deployed to **Google Cloud Run** and is publicly available at the URL listed at the top of this document. The deployment process involved:
1.  Writing a `Dockerfile` to containerize the Streamlit application.
2.  Pushing the container image to **Google Artifact Registry**.
3.  Deploying the image from Artifact Registry to a **Cloud Run** service, passing API keys as secure environment variables.

---

## 📜 Our Development Journey: A Retrospective

This project's development was a realistic simulation of a real-world engineering challenge, defined by adaptation and problem-solving:

* **Initial MVP & Quota Errors:** We began by building a simple, stateless app but immediately hit the API rate limits of OpenAI's free tier. This forced an early pivot.
* **Building Resilience:** To solve this, we integrated a second provider (Google Gemini) and, more importantly, implemented a professional retry mechanism using the `tenacity` library. This made the app resilient to transient API failures.
* **Architectural Refactor to a Chatbot:** We converted the entire application from a stateless, one-shot tool into a stateful, conversational chatbot using Streamlit's `st.session_state`. This was the most significant architectural change and unlocked a true mock-interview experience.
* **Layering Advanced Features:** On top of the chat foundation, we layered on multiple advanced features, including RAG for contextual analysis of job descriptions, an "LLM as a Judge" for meta-critiques, and real-time cost tracking.
* **Professional Deployment:** The final phase involved containerizing the application with Docker and navigating the complexities of a Google Cloud deployment, including IAM permissions and service configuration, to launch the app publicly.

---

## 📸 Screenshots

**Contain Screen shots**
