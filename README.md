# \# 🎙️ Multilingual Voice AI Agent (Gemini 3 Flash + Twilio)

# 

# A real-time, AI-powered voice assistant that handles phone calls, detects the user's language (Hindi or English) automatically, and responds in a natural, human-like voice using \*\*Google Gemini 3 Flash\*\* and \*\*Twilio\*\*.

# 

# \---

# 

# \## 🛠️ Step-by-Step Installation \& Setup Guide

# 

# Follow these exact steps to get the project running on your local machine:

# 

# \### 1️⃣ Prerequisites

# Before you start, make sure you have:

# \* \*\*Python 3.x\*\* installed.

# \* A \*\*Google AI Studio\*\* API Key (for Gemini).

# \* A \*\*Twilio\*\* Account (SID, Auth Token, and a Twilio Number).

# \* \*\*Ngrok\*\* installed for local tunneling.

# 

# \### 2️⃣ Install Required Libraries

# Open your terminal or CMD and run:

# ```bash

# pip install flask twilio google-genai

# 3️⃣ Start Ngrok Tunneling

# Twilio needs a public URL to talk to your computer. Run this command:

# 

# Bash

# ngrok http 5000

# Important: Copy the Forwarding URL (e.g., https://your-id.ngrok-free.app).

# 

# 4️⃣ Configure Twilio Webhook

# Go to your Twilio Console.

# 

# Select your Active Number > Voice \& Fax section.

# 

# In "A CALL COMES IN", paste your Ngrok URL and add /voice at the end.

# 

# Example: https://your-id.ngrok-free.app/voice

# 

# Set method to HTTP POST and click Save.

# 

# 5️⃣ Run the AI Server (app.py)

# Open app.py and paste your Gemini API Key.

# 

# Run the server:

# 

# Bash

# python app.py

# 6️⃣ Trigger the Call (Phone.py)

# Open Phone.py and update your Twilio SID, Token, and Ngrok URL.

# 

# Run the script to receive a call on your phone:

# 

# Bash

# python Phone.py

# 📋 Project Features

# Language Detection: Automatically switches between Hindi and English.

# 

# Context Memory: Remembers the conversation using Gemini's chat\_session.

# 

# Neural Voice: Uses Polly.Aditi for a realistic Indian female voice.

# 

# Continuous Interaction: The call stays active until the user hangs up.

# 

# 📂 Project Files Structure

# app.py: Main Flask server logic.

# 

# Phone.py: Script to initiate the outbound call.

# 

# requirements.txt: Dependencies list.

# 

# .gitignore: Files to exclude from GitHub.

# 

# ⚠️ Troubleshooting

# Error 404: Check if your Ngrok URL is correctly updated in the Twilio Console.

# 

# Error 429: Gemini API rate limit reached. Wait for 1 minute and try again.

# 

# No Voice: Ensure you are using a verified number if you are on a Twilio Trial account.

# 

# 

# 

