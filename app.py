import os
from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse, Gather
from google import genai

app = Flask(__name__)

# --- CONFIGURATION ---
# Using your new API Key 
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
MODEL_NAME = "your-chosen-model"  # e.g., "gemini-2.0-flash"

client = genai.Client(api_key=GEMINI_API_KEY)

# Global Chat Session to keep context/memory alive
chat_session = client.chats.create(model=MODEL_NAME)

@app.route("/voice", methods=['POST'])
def voice_start():
    print("\n[LOG] Call Started - Listening for Hindi & English")
    response = VoiceResponse()
    
    # Primary listener set to both Hindi (hi-IN) and Indian English (en-IN)
    gather = Gather(input='speech', action='/respond', timeout=5, language='hi-IN, en-IN')
    gather.say("Namaste! Hello! Main aapki kaise madad kar sakti hoon? How can I help you today?", 
               voice='Polly.Aditi', language='hi-IN')
    response.append(gather)
    
    # Fallback if user doesn't speak
    response.redirect('/voice')
    return str(response)

@app.route("/respond", methods=['POST'])
def handle_response():
    user_speech = request.values.get('SpeechResult', '')
    # Twilio sends which language it detected in the 'Language' parameter
    detected_lang = request.values.get('Language', 'hi-IN') 
    
    response = VoiceResponse()

    if user_speech:
        print(f"[LOG] User said ({detected_lang}): {user_speech}")
        try:
            # THE MULTILINGUAL MIRROR PROMPT
            prompt = (
                f"User input: '{user_speech}'. "
                f"Detected language context: {detected_lang}. "
                "CRITICAL INSTRUCTION: Reply in the EXACT SAME language used by the user. "
                "If they speak Hindi, reply in natural Hindi. If English, reply in English. "
                "Keep the response short (2-3 sentences) and conversational. "
                "Do not mix languages unless the user did."
            )

            # Sending message through the session to maintain memory
            result = chat_session.send_message(prompt)
            bot_reply = result.text
            print(f"[LOG] Gemini Reply: {bot_reply}")

            # Prepare to listen again after speaking
            gather = Gather(input='speech', action='/respond', timeout=5, language='hi-IN, en-IN')
            
            # Use the detected language for the voice engine to avoid accents
            # Polly.Aditi is bilingual and handles both perfectly.
            gather.say(bot_reply, voice='Polly.Aditi', language=detected_lang)
            response.append(gather)
            
            # Keep the loop going
            response.redirect('/respond')

        except Exception as e:
            print(f"[ERROR]: {e}")
            response.say("Maaf kijiye, error aaya hai. I encountered an error.", voice='Polly.Aditi')
            response.redirect('/respond')
    else:
        # Handling silence
        print("[LOG] Silence detected.")
        gather = Gather(input='speech', action='/respond', timeout=5, language='hi-IN, en-IN')
        gather.say("Main sun rahi hoon. I am listening.", voice='Polly.Aditi')
        response.append(gather)

    return str(response)

if __name__ == "__main__":
    print(f"[LOG] Server active on Port 5000 using {MODEL_NAME}")
    app.run(port=5000)