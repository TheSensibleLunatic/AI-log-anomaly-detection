# src/app.py
from flask import Flask, request, jsonify
# from tensorflow.keras.models import load_model
# import numpy as np

app = Flask(__name__)

# In a real app, you would load your trained LSTM autoencoder model
# and the tokenizer used during training.
# model = load_model('models/lstm_autoencoder.h5')
# with open('models/tokenizer.pkl', 'rb') as handle:
#     tokenizer = pickle.load(handle)

@app.route('/check-log', methods=['POST'])
def check_log():
    data = request.get_json()
    if not data or 'log_message' not in data:
        return jsonify({'error': 'Invalid input'}), 400

    log_message = data['log_message']
    
    # --- MOCK RESPONSE ---
    # This simulates the model's output for demonstration.
    import numpy as np
    is_anomaly = False
    reconstruction_error = np.random.rand() * 0.1 # Normal error
    
    if "critical" in log_message.lower() or "failed" in log_message.lower():
        is_anomaly = True
        reconstruction_error = np.random.rand() * 0.5 + 0.4 # Anomalous error
    
    response = {
        'is_anomaly': is_anomaly,
        'reconstruction_error': round(reconstruction_error, 4)
    }
    # --- END MOCK RESPONSE ---

    # Real implementation would be:
    # sequence = tokenizer.texts_to_sequences([log_message])
    # padded_sequence = pad_sequences(sequence, maxlen=MAX_SEQ_LEN)
    # reconstructed_sequence = model.predict(padded_sequence)
    # error = np.mean(np.square(padded_sequence - reconstructed_sequence))
    # ... logic to compare error with threshold ...

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True, port=5005)
