from fastapi import APIRouter, Request
from twilio.twiml.voice_response import VoiceResponse
from .speech_handler import transcribe_audio
from .bot_logic import qualify_lead
from .crm_sync import sync_to_hubspot

router = APIRouter()

@router.post("/incomming-call")
async def incoming_call(request: Request):
    response = VoiceResponse()
    response.say("Hello! I'm your real estate assistant. Please describe your needs after the beep.")
    response.record(transcribe=True, maxLength=30, action="/transcribe", method="POST")
    return str(response)

@router.post("/transcribe")
async def transcribe(request: Request):
    data = await request.form()
    audio_url = data.get("RecordingUrl")
    transcript = transcribe_audio(audio_url)
    lead_data = qualify_lead(transcript)
    sync_to_hubspot(lead_data)
    return {"transcript": transcript, "qualified_data": lead_data}