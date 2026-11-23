
"""
Mock LLM API for BhukkadBites.
Simulates customer feedback categorization.
"""

def mock_llm_api(comment):
    """Simulate an LLM response for customer feedback."""

    text = comment.lower()

    if any(word in text for word in ["late", "delay", "delivery", "driver"]):
        category = "Delivery Issue"
        sentiment = "Negative"

    elif any(word in text for word in ["cold", "taste", "quality", "spoiled"]):
        category = "Food Quality"
        sentiment = "Negative"

    elif any(word in text for word in ["missing", "wrong", "incorrect"]):
        category = "Order Issue"
        sentiment = "Negative"

    elif any(word in text for word in ["packaging", "leaking", "damaged"]):
        category = "Packaging Issue"
        sentiment = "Negative"

    elif any(word in text for word in ["excellent", "great", "delicious", "good"]):
        category = "Positive Feedback"
        sentiment = "Positive"

    else:
        category = "Other"
        sentiment = "Neutral"

    return {
        "category": category,
        "sentiment": sentiment
    }


# Test the mock API
if __name__ == "__main__":

    test_feedback = [
        "Food was cold and delivery was late.",
        "The driver was rude.",
        "The packaging was leaking.",
        "My order was missing an item.",
        "The food was delicious and excellent."
    ]

    for comment in test_feedback:
        result = mock_llm_api(comment)

        print("\nFeedback:", comment)
        print("Result:", result)