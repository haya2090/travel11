# Python AI & Machine Learning Projects

A collection of Python-based projects exploring Artificial Intelligence, Machine Learning, Natural Language Processing (NLP), and automation.

This repository contains practical implementations of AI-powered applications, including a personal voice assistant and an SMS spam classification system.

## Projects Included

### 1. Zaro – Personal AI Voice Assistant

A Python-based personal AI assistant designed to interact with users through voice commands and provide helpful responses.

**Features**
- Voice input using Speech Recognition.
- Text-to-speech responses using `pyttsx3`.
- AI-powered conversational responses using OpenAI.
- Basic emotion detection from text.
- User memory storage using JSON.
- Open websites and launch basic Windows applications.
- Retrieve weather information using OpenWeatherMap.
- Search for information using Wikipedia.
- Display current date and time.

**Technologies**
- Python
- OpenAI API
- SpeechRecognition
- pyttsx3
- Requests
- Wikipedia
- JSON

**Run the application**

```bash
python "ai project.py"
```

Configure your API keys before running the application.

### 2. SMS Spam Classification

A machine learning application that classifies SMS messages as spam or not spam using Natural Language Processing and Logistic Regression.

**Features**
- Accepts SMS text as user input.
- Cleans and preprocesses text data.
- Removes stop words and applies lemmatization.
- Converts text into numerical features using TF-IDF.
- Trains a Logistic Regression classification model.
- Displays the predicted message category.
- Provides an interactive interface using Streamlit.

**Technologies**
- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- TF-IDF
- Logistic Regression
- Streamlit

**Run the application**

```bash
streamlit run miniproject.py
```

The application requires a `spam.csv` dataset containing the `v1` and `v2` columns. Make sure the dataset is available in the working directory before running it.

## Repository Structure

```text
travel11/
│
├── travel/
│   ├── ai project.py
│   ├── miniproject.py
│   └── Untitled-1.py
│
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/haya2090/travel11.git
```

2. Navigate to the project directory:

```bash
cd travel11/travel
```

3. Install the required Python libraries:

```bash
pip install pandas numpy streamlit scikit-learn nltk requests wikipedia SpeechRecognition pyttsx3 openai==0.28.1
```

4. Configure the required API credentials and datasets.

5. Run the project you want to explore using the commands above.

## Learning Objectives

- Understand practical applications of Artificial Intelligence.
- Explore machine learning classification techniques.
- Learn text preprocessing and NLP workflows.
- Work with voice recognition and speech synthesis.
- Build interactive Python applications.
- Integrate external APIs into Python projects.

## Future Improvements

- Organize projects into separate repositories.
- Add a requirements.txt file for dependency management.
- Improve error handling and application structure.
- Add screenshots and usage demonstrations.
- Improve the assistant's conversational and memory capabilities.
- Evaluate and document the spam classifier's performance.

## Author

**Shainaz Khan**

GitHub: [@haya2090](https://github.com/haya2090)

---

This repository is part of my learning journey in Python, Artificial Intelligence, and Machine Learning.
