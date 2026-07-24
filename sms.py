"""Send a test SMS after loading Twilio credentials from a local .env file."""

import os

from dotenv import load_dotenv
from twilio.rest import Client


def main() -> None:
    load_dotenv()
    required = ("TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_FROM_NUMBER", "TWILIO_TO_NUMBER")
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise SystemExit("Missing " + ", ".join(missing) + ". Copy .env.example to .env and set the values.")

    client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])
    message = client.messages.create(
        body="Fall-detection SMS configuration test.",
        from_=os.environ["TWILIO_FROM_NUMBER"],
        to=os.environ["TWILIO_TO_NUMBER"],
    )
    print(f"Message sent: {message.sid}")


if __name__ == "__main__":
    main()
