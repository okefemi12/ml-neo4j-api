def load_model():
    """Loads the ML model weights into memory."""
    print("Loading ML model...")
    # TODO: The model will be here 
    dummy_model = "Dummy Model Instance"
    return dummy_model

def make_prediction(model, data: dict):
    """Handles the actual inference logic."""
    # Replaced with the actual model.predict(data)
    
    mock_prediction = data.get("feature_2", 0) * 2.5
    
    return {
        "prediction": mock_prediction,
        "confidence": 0.95,
        "status": "success"
    }