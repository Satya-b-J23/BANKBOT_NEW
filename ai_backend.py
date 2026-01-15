# ai_backend.py - DEBUG VERSION
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import time

app = Flask(__name__)
CORS(app)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Direct proxy to Ollama with DEBUG printing"""
    try:
        data = request.json
        user_prompt = data.get('prompt', '')
        
        # --- FORCE FIX: HARDCODE THE MODEL ---
        # We ignore what the website sends and use the one you installed
        model = "phi3:latest" 
        # -------------------------------------

        print(f"\n--- NEW REQUEST ---")
        print(f"📝 Prompt: {user_prompt[:50]}...")
        print(f"🤖 Model forced to: {model}")

        if not user_prompt:
            return jsonify({"error": "No query provided"}), 400

        # System prompt for banking
        banking_prompt = """You are NEXA BANK AI. Answer banking questions briefly.
        If asked about non-banking topics, say 'I specialize in banking only'."""

        # Send to Ollama
        print(f"📡 Sending to Ollama...")
        response = requests.post(
            'http://localhost:11434/api/chat',
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": banking_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "stream": False,
                "options": {"temperature": 0.3, "num_predict": 150}
            },
            timeout=30
        )

        # DEBUG: Print exactly what Ollama said
        print(f"⬅️ Ollama Status Code: {response.status_code}")
        
        if response.status_code == 200:
            ai_data = response.json()
            answer = ai_data["message"]["content"]
            print(f"✅ Success! Reply: {answer[:30]}...")
            return jsonify({
                "response": answer,
                "model": model,
                "timestamp": time.time()
            })
        else:
            # If Ollama fails, print the REAL error text
            print(f"❌ OLLAMA FAILURE: {response.text}")
            return jsonify({
                "error": f"Ollama Error ({response.status_code}): {response.text}"
            }), response.status_code

    except Exception as e:
        print(f"🔥 CRASH: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "model_used": "phi3:latest"})

if __name__ == '__main__':
    print("---------------------------------------")
    print("   BANKBOT DEBUG BACKEND RUNNING")
    print("   Force Model: phi3:latest")
    print("---------------------------------------")
    app.run(host='0.0.0.0', port=5000, debug=True)