from taipy.gui import Gui, notify
from transformers import pipeline
import pandas as pd

sentiment_model = pipeline("sentiment-analysis")

text = ""
sentiment = ""
confidence = ""

history_df = pd.DataFrame(columns=["Text", "Sentiment", "Confidence"])

def analyze(state):
    if state.text.strip() == "":
        notify(state, "warning", "Please enter text")
        return
    try:
        result = sentiment_model(state.text)[0]
        label = result["label"]
        score = round(result["score"] * 100, 2)
        
        state.sentiment = label
        state.confidence = f"{score}%"
        
        short = state.text[:55] + "..." if len(state.text) > 55 else state.text
        new_row = pd.DataFrame({
            "Text": [short],
            "Sentiment": ["🟢 Positive" if label == "POSITIVE" else "🔴 Negative"],
            "Confidence": [f"{score}%"],
        })
        state.history_df = pd.concat([new_row, state.history_df], ignore_index=True)
    except Exception as e:
        notify(state, "error", str(e))

page = """
<|part|class_name=container|
# 🧠 AI Sentiment Analyzer

<|layout|columns=4 1|class_name=form-row|
<|{text}|input|multiline=True|lines_shown=3|class_name=plain-input|>
<|Analyze |button|on_action=analyze|class_name=plain-btn|>
|>

<|part|class_name=results|
**Result:** <|{"🟢 Positive" if sentiment == "POSITIVE" else ("🔴 Negative" if sentiment == "NEGATIVE" else "⚪ None")}|text|> | 
**Confidence:** <|{confidence}|text|>
|>

### 📜 History
<|{history_df}|table|show_all=True|page_size=10|>
|>
"""

Gui(page).run(title="AI Sentiment Analyzer", margin="0px", dark_mode=False, css_file="app.css")