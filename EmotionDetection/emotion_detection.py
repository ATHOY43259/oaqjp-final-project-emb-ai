"""Emotion detection module using local HuggingFace Transformers (fully offline)."""
from transformers import pipeline

# Load model once at module level (downloads on first run, then cached locally)
_classifier = None


def _get_classifier():
    """Lazy-load the emotion classifier pipeline."""
    global _classifier  # pylint: disable=global-statement
    if _classifier is None:
        _classifier = pipeline(
            task="text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None
        )
    return _classifier


def emotion_detector(text_to_analyse):
    """
    Detect emotions from the given text using a local transformer model.

    Args:
        text_to_analyse (str): The text to analyze for emotions.

    Returns:
        dict: A dictionary containing emotion scores and dominant emotion.
    """
    if not text_to_analyse or not text_to_analyse.strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    try:
        classifier = _get_classifier()
        results = classifier(text_to_analyse)

        # results is a list of list of dicts: [[{label, score}, ...]]
        if isinstance(results[0], list):
            emotion_list = results[0]
        else:
            emotion_list = results

        label_map = {
            'anger': 'anger',
            'disgust': 'disgust',
            'fear': 'fear',
            'joy': 'joy',
            'sadness': 'sadness',
            'surprise': 'joy',
            'neutral': 'sadness'
        }

        scores = {'anger': 0.0, 'disgust': 0.0, 'fear': 0.0, 'joy': 0.0, 'sadness': 0.0}

        for item in emotion_list:
            label = item['label'].lower()
            score = round(item['score'], 4)
            if label in label_map:
                mapped = label_map[label]
                scores[mapped] = max(scores[mapped], score)

        dominant_emotion = max(scores, key=scores.get)

        return {
            'anger': scores['anger'],
            'disgust': scores['disgust'],
            'fear': scores['fear'],
            'joy': scores['joy'],
            'sadness': scores['sadness'],
            'dominant_emotion': dominant_emotion
        }

    except (ValueError, KeyError, IndexError):
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
