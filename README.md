# Assignment 4: Demonstration Work with Taipy

**Name:** Prayag Das | **Enrollment No:** 23UCS078 | **Section:** B | **Course:** Artificial Intelligence

---

## 1. Problem Identification

Understanding the **emotional tone** of written text is a key challenge in modern AI. Applications range from analyzing product reviews and social media posts to monitoring customer feedback at scale. Manual classification is slow, inconsistent, and does not scale.

**Problem:** Given any piece of natural language text, automatically detect whether the sentiment expressed is **Positive** or **Negative** — a classic pattern identification task in NLP.

---

## 2. Solution Demonstration

### Tool Used: Taipy

Taipy is a Python-native framework for building interactive, data-driven web applications without writing HTML or JavaScript. It directly binds Python variables to UI components via a reactive state model.

### ML Model

The app uses HuggingFace's **DistilBERT** transformer fine-tuned on the SST-2 sentiment dataset (~91% accuracy). The `transformers.pipeline("sentiment-analysis")` call handles inference entirely in Python.

### Taipy Components Used

| Component                     | Purpose                                 |
| ----------------------------- | --------------------------------------- |
| `<\|input\|multiline=True\|>` | Multi-line text input area              |
| `<\|button\|on_action\|>`     | Trigger analysis                        |
| `<\|text\|>`                  | Display result label dynamically        |
| `<\|table\|>`                 | Live session history (Pandas DataFrame) |
| `<\|layout\|columns\|>`       | Side-by-side input + button row         |
| `<\|part\|class_name\|>`      | Layout sections with CSS classes        |
| `notify(state, ...)`          | Warning / error feedback                |

### How It Works

```
User types text  →  Analyze button  →  HuggingFace Pipeline
                                              ↓
                                    POSITIVE / NEGATIVE + confidence score
                                              ↓
                                    Taipy state update  →  UI re-renders
                                              ↓
                                    Pandas DataFrame   →  History table
```

---

## 3. Presentation & Setup

### Project Structure

```
sentiment analyzer/
├── app.py            # UI layout, state variables, ML inference logic
├── app.css           # Custom CSS styling
├── requirements.txt  # Dependencies
└── README.md
```

### Run the App

```bash
# 1. Activate virtual environment
venv\Scripts\activate

# 2. Install dependencies (first time only)
pip install -r requirements.txt

# 3. Start the app
python app.py
```

Open browser at: **http://127.0.0.1:5000**

![alt text](<Screenshot 2026-03-08 160927.png>)

### Sample Output

| Input                           | Result      | Confidence |
| ------------------------------- | ----------- | ---------- |
| "I absolutely love this!"       | ✅ Positive | 99.99%      |
| "This is the worst experience." | ❌ Negative | 99.98%      |
| "Surprisingly good movie."      | ✅ Positive | 99.99%      |
| "It was okay, nothing special." | ❌ Negative | 98.21%     |

---
