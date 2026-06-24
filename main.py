from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import smtplib
from email.mime.text import MIMEText

app = FastAPI()

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request Model
class ContactForm(BaseModel):
    name: str
    email: str
    message: str


# Test Route
@app.get("/")
def home():
    return {"status": "FastAPI is running"}


# Contact Route
@app.post("/contact")
async def contact(data: ContactForm):

    # Your Gmail Address
    sender_email = "serialin---@gmail.com"

    # Gmail App Password (NOT your normal Gmail password)
    app_password = "-------------"

    body = f"""
New Contact Form Submission

Name: {data.name}
Email: {data.email}

Message:
{data.message}
"""

    msg = MIMEText(body)
    msg["Subject"] = "New Contact Form Message"
    msg["From"] = sender_email
    msg["To"] = sender_email

    try:
        print("\n" + "=" * 60)
        print("NEW CONTACT FORM SUBMISSION")
        print("=" * 60)
        print(f"Name    : {data.name}")
        print(f"Email   : {data.email}")
        print(f"Message : {data.message}")

        print("\nConnecting to Gmail SMTP...")

        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            print("Starting TLS...")
            server.starttls()

            print("Logging into Gmail...")
            server.login(sender_email, app_password)

            print("Login Successful")

            print("Sending Email...")
            server.send_message(msg)

            print("Email Sent Successfully")

        print("=" * 60)

        return {
            "success": True,
            "message": "Email sent successfully"
        }

    except Exception as e:
        print("\nERROR OCCURRED")
        print(type(e).__name__)
        print(str(e))
        print("=" * 60)

        return {
            "success": False,
            "error": str(e)
        }
    