# Anonymous SMS Sender

A Python-based application to send anonymous SMS messages to Bangladeshi phone numbers.

## Features

- Send SMS to BD phone numbers anonymously
- Support for multiple SMS gateways
- Bulk SMS sending capability
- Simple command-line interface
- Secure and privacy-focused

## Requirements

- Python 3.7+
- requests library
- python-dotenv library

## Installation

```bash
git clone https://github.com/mdmarufmir/AnonymousSMS.git
cd AnonymousSMS
pip install -r requirements.txt
```

## Configuration

1. Create a `.env` file in the root directory:

```env
SMS_API_KEY=your_api_key_here
SMS_GATEWAY=your_gateway_choice
DEFAULT_SENDER_NAME=Anonymous
```

2. Supported SMS gateways:
   - Twilio
   - Nexmo/Vonage
   - Fast2SMS
   - Custom Gateway

## Usage

### Send Single SMS

```python
from sms_sender import SMSSender

sender = SMSSender()
result = sender.send_sms(
    phone_number="+8801234567890",
    message="Your anonymous message here"
)
print(result)
```

### Send Bulk SMS

```python
from sms_sender import SMSSender

sender = SMSSender()
phone_numbers = [
    "+8801234567890",
    "+8809876543210",
    "+8801112223333"
]

result = sender.send_bulk_sms(
    phone_numbers=phone_numbers,
    message="Your bulk message"
)
print(result)
```

## API Reference

### SMSSender Class

#### Methods

- `send_sms(phone_number, message)` - Send SMS to a single number
- `send_bulk_sms(phone_numbers, message)` - Send SMS to multiple numbers
- `check_balance()` - Check remaining SMS balance
- `get_delivery_status(message_id)` - Get delivery status of sent SMS

## Security & Privacy

- Never logs phone numbers or message content
- Uses secure API connections (HTTPS)
- API keys stored in environment variables
- Support for SOCKS5 proxy for additional anonymity

## Legal Notice

This tool is provided for educational and legitimate purposes only. Users are responsible for complying with local laws and regulations regarding SMS communications in their jurisdiction.

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## License

MIT License - see LICENSE file for details

## Disclaimer

This project is for educational purposes. Unauthorized or malicious use is prohibited.
