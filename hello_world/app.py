import json
import os
from google.oauth2 import id_token
from google.auth.transport import requests

GOOGLE_CLIENT_ID = "1098617154874-bj4374b5o1qd8ql8o92a8elq56c8a2u0.apps.googleusercontent.com"

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        token = body.get("token")

        if not token:
            return response(400, {"error": "Missing token"})

        # 🔐 Verify Google token
        idinfo = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            GOOGLE_CLIENT_ID
        )

        # Extract user info
        user = {
            "email": idinfo.get("email"),
            "name": idinfo.get("name"),
            "google_id": idinfo.get("sub")
        }

        return response(200, {
            "message": "Login successful",
            "user": user
        })

    except Exception as e:
        return response(403, {"error": str(e)})


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "http://localhost:5500",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "OPTIONS,POST"
        },
        "body": json.dumps(body)
    }