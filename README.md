# EduBuddy

An AI-powered educational assistant designed to help students from grades 5-10 explore and learn across multiple subjects.

## Features

- **Interactive Learning**: Chat-based interface for asking questions and understanding concepts
- **Multi-Subject Support**: English, Mathematics, Biology, Physics, Chemistry, Computer Science, Economics, Geography, and History
- **Grade-Specific Content**: Tailored responses based on the selected class (5-10)
- **Study Tools**:
  - Exam and lesson plan creation
  - Practice problems with step-by-step solutions
  - Study tips and time management strategies
  - Project and research guidance
  - Note-taking and presentation skills
  - Stress management and goal setting

## Tech Stack

- **Frontend**: Streamlit
- **AI Model**: Llama Models (via Groq API)
- **Language**: Python

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yennares/edubuddy.git
cd edubuddy
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   - Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
   - Open `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. Run the application:
```bash
streamlit run app.py
```

## Usage

1. Select your class/grade level from the dropdown
2. Choose the subject you need help with
3. Start asking questions in the chat interface
4. Get personalized, age-appropriate educational assistance

## License

MIT License
