# 📄 AI Job Recommender & Career Analyzer

Welcome to the **AI Job Recommender & Career Analyzer**! This project is an intelligent system designed to help job seekers land their dream roles by analyzing their resumes, identifying skill gaps, creating personalized career roadmaps, and providing real-time job recommendations using advanced AI.

---

## 📸 Project Demo

Here is a glimpse of the working project:

### 1. Resume Upload & Summary
![Resume Upload](demo/gen1.png)

### 2. Skill Gaps Analysis
![Skill Gaps](demo/gen2.png)

### 3. Future Roadmap & Strategy
![Future Roadmap](demo/gen3.png)

### 4. Job Keywords Extraction
![Keywords](demo/gen4.png)

### 5. Live Job Recommendations (LinkedIn & Naukri)
![Job Recommendations](demo/gen5.png)

---

## 🚀 Features

- **Resume Parsing & Summarization**: Extracts text from your uploaded PDF resume and concisely summarizes your experience, education, and skills.
- **Skill Gap Identification**: AI-driven analysis of your resume to pinpoint missing skills, certifications, and experience required for top-tier roles.
- **Personalized Career Roadmap**: Generates a step-by-step preparation strategy, including skills to learn and industry exposure needed.
- **Smart Job Search Keywords**: Automatically extracts the most relevant search keywords based on your profile to optimize job hunting.
- **Real-Time Job Fetching**: Integrates with LinkedIn and Naukri APIs/Scrapers to present live job openings matching your profile directly on the dashboard.

---

## 🛠️ Tech Stack & Architecture

This application is built using a modern, scalable, and AI-driven technology stack:

### Frontend & UI
* **Streamlit**: Used as the core framework for building a sleek, responsive, and interactive web application entirely in Python. It handles file uploads, complex UI rendering, and state management seamlessly.

### AI & NLP Engine
* **Groq API**: We leverage Groq's blazing-fast inference API (formerly using OpenAI) to process natural language. It handles resume summarization, gap analysis, roadmap generation, and keyword extraction with incredibly low latency.
* **PyPDF2 / pdfplumber** *(via src/helper.py)*: Used to parse and extract raw text from PDF resumes efficiently.

### Data Aggregation
* **Custom Scrapers / Job APIs**: The `src/job_api.py` utilizes custom logic to fetch the latest job postings from LinkedIn and Naukri (India) based on dynamically generated keywords.

### Infrastructure & Containerization
* **Docker**: The entire application, including its dependencies, is containerized using a Dockerfile. This ensures environments are consistent from development to production.

---

## 🔄 CI/CD Pipeline: The Deployment Story

We have implemented a robust Continuous Integration and Continuous Deployment (CI/CD) pipeline to automate the deployment process efficiently directly on an AWS EC2 instance.

**The Flow:**
1. **Push Code**: The developer pushes code changes to the GitHub Repository.
2. **Webhook Trigger**: A configured GitHub Webhook automatically triggers the Jenkins server (running on the EC2 instance on port 8080).
3. **Pipeline Execution**: 
   - Jenkins checks out the latest code (**Clone Repo**).
   - It builds the new Docker image locally on the runner (**Build Docker Image**).
   - The old Docker container is safely stopped and removed (**Stop Old Container**).
   - The new Docker container is run and exposed on port 8501, securely injecting environment variables like the `GROQ_API_KEY` from Jenkins credentials (**Run New Container**).
4. **Reverse Proxy**: Nginx (running on port 80) acts as a reverse proxy, routing incoming public internet traffic directly to the Docker container on port 8501.

**Pipeline Visualization:**

```mermaid
graph TD
    A[Developer] -->|1️⃣ Push Code| B(GitHub Repository)
    B -->|2️⃣ Webhook Trigger| C[Jenkins<br>Running on EC2 :8080]
    
    subgraph Jenkins Pipeline
        C --> D[Clone Repo]
        D --> E[Build Docker Image]
        E --> F[Stop Old Container]
        F --> G[Run New Container]
    end
    
    G -->|3️⃣ Deploy| H[Docker Container<br>Port 8501]
    H -->|4️⃣ Reverse Proxy| I[Nginx<br>Port 80]
    I -->|Public Access| J((Users Access App<br>Public IP))
    
    classDef plain fill:#f9f9f9,stroke:#333,stroke-width:2px;
    class A,B,C,H,I,J plain;
```

---

## 💻 How to Run Locally

If you want to run this application on your local machine, follow these steps:

### Prerequisites
- Python 3.9+
- A valid Groq API Key

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd genAI_job_recommander
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY="your_groq_api_key_here"
   ```

5. **Run the Application:**
   ```bash
   streamlit run app.py
   ```
   The app will typically be available at `http://localhost:8501`.

---

## 🐳 Running via Docker

You can also run the application using Docker, ensuring that you don't need to configure Python environments locally.

1. **Build the image:**
   ```bash
   docker build -t job-recommender-app .
   ```

2. **Run the container:**
   ```bash
   docker run -d -p 8501:8501 --name job-app -e GROQ_API_KEY="your_groq_api_key_here" job-recommender-app
   ```
   Visit `http://localhost:8501` to use the application.

---

