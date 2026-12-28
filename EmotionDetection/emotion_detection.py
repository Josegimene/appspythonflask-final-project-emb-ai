"""Detección de emociones mediante la biblioteca Watson NLP."""
import json

import requests


def emotion_detector(text_to_analyze):
    """Analiza el texto y devuelve las puntuaciones y la emoción dominante."""
    url = ('https://sn-watson-emotion.labs.skills.network/v1/'
           'watson.runtime.nlp.v1/NlpService/EmotionPredict')
    headers = {
        "grpc-metadata-mm-model-id":
            "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=input_json, headers=headers, timeout=30)
    keys = ['anger', 'disgust', 'fear', 'joy', 'sadness']

    if response.status_code == 400:
        return dict.fromkeys(keys + ['dominant_emotion'])

    formatted_response = json.loads(response.text)
    emotions = formatted_response['emotionPredictions'][0]['emotion']

    result = {key: emotions[key] for key in keys}
    result['dominant_emotion'] = max(result, key=result.get)

    return result