#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.request


def main():
    parser = argparse.ArgumentParser(description="Send email via Mailtrap API")
    parser.add_argument("--to", help="Recipient email (defaults to MAILTRAP_TO)")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--from", dest="sender", help="Sender email (defaults to MAILTRAP_FROM)")
    parser.add_argument("--from-name", dest="sender_name", help="Sender display name (defaults to MAILTRAP_FROM_NAME)")
    parser.add_argument("--body", help="Plain-text email body (reads from stdin if omitted)")
    parser.add_argument("--html", help="HTML email body")
    args = parser.parse_args()

    api_token = os.environ.get("MAILTRAP_API_TOKEN")
    default_to = os.environ.get("MAILTRAP_TO")
    default_from = os.environ.get("MAILTRAP_FROM")
    default_from_name = os.environ.get("MAILTRAP_FROM_NAME")

    if not api_token:
        print("Error: MAILTRAP_API_TOKEN environment variable must be set", file=sys.stderr)
        sys.exit(1)

    recipient = args.to or default_to
    if not recipient:
        print("Error: provide --to or set MAILTRAP_TO", file=sys.stderr)
        sys.exit(1)

    sender = args.sender or default_from
    if not sender:
        print("Error: provide --from or set MAILTRAP_FROM", file=sys.stderr)
        sys.exit(1)

    sender_name = args.sender_name or default_from_name

    body = args.body if args.body else (None if args.html else sys.stdin.read())

    from_field = {"email": sender}
    if sender_name:
        from_field["name"] = sender_name

    payload_dict = {
        "from": from_field,
        "to": [{"email": recipient}],
        "subject": args.subject,
    }
    if body:
        payload_dict["text"] = body
    if args.html:
        payload_dict["html"] = args.html

    payload = json.dumps(payload_dict).encode()

    req = urllib.request.Request(
        "https://send.api.mailtrap.io/api/send",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json",
            "User-Agent": "curl/7.88.1",  # Mailtrap's WAF seems to block Python's default UA
        },
    )

    with urllib.request.urlopen(req) as resp:
        print(f"Email sent to {recipient} (status {resp.status})")


if __name__ == "__main__":
    main()
