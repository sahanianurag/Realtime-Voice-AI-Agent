from twilio.rest import Client

# Copy details from Twilio Console se ye details copy karein
account_sid = 'YOUR_TWILIO_ACCOUNT_SID'
auth_token = 'YOUR_TWILIO_AUTH_TOKEN'
twilio_number = ''
my_number = ''  # Aapka apna number (verified wala)

# Aapka ngrok URL jo /voice par point kar raha ho
ngrok_url = ''

client = Client(account_sid, auth_token)

# Call trigger karne ka code
call = client.calls.create(
    url=ngrok_url,
    to=my_number,
    from_=twilio_number
)

print(f"Call start ho gayi hai! SID: {call.sid}")