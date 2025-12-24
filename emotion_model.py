from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def detect_emotion(text):
    predictions = emotion_classifier(text)[0]
    emotion = max(predictions, key=lambda x: x['score'])
    return emotion['label'], round(emotion['score'], 2)
