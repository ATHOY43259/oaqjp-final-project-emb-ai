# Emotion Detector

An AI-based web application that detects emotions in text using the **Watson NLP** library.

## Project Overview

This project uses IBM Watson NLP to analyze text and identify the following emotions:
- Anger
- Disgust
- Fear
- Joy
- Sadness

It also identifies the **dominant emotion** in the given text.

## Project Structure

```
oaqjp-final-project-emb-ai/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── README.md
```

## Setup & Installation

```bash
pip install flask requests pylint pytest
```

## Running the Application

```bash
python3 server.py
```

Then open your browser at: `http://localhost:5000`

## Running Unit Tests

```bash
python3 -m pytest test_emotion_detection.py -v
```

## Static Code Analysis

```bash
pylint server.py
```

## API Endpoint

```
GET /emotionDetector?textToAnalyze=<your text here>
```

**Example response:**
```
For the given statement, the system response is 'anger': 0.012,
'disgust': 0.003, 'fear': 0.008, 'joy': 0.956 and 'sadness': 0.014.
The dominant emotion is joy.
```

## Technologies Used

- Python 3
- Flask
- IBM Watson NLP
- Pylint
- Pytest
