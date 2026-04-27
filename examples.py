#!/usr/bin/env python3
"""
Examples of using the Anonymous SMS Sender
"""

from sms_sender import SMSSender
import json

# Example 1: Send single SMS
print("=== Example 1: Send Single SMS ===")
sender = SMSSender()
result = sender.send_sms(
    phone_number="+8801234567890",
    message="Hello! This is a test message from Anonymous SMS Sender."
)
print(json.dumps(result, indent=2))
print()

# Example 2: Send bulk SMS
print("=== Example 2: Send Bulk SMS ===")
phone_numbers = [
    "01234567890",
    "+8801987654321",
    "880-1-5555-6666"
]
message = "Bulk message to multiple recipients"
result = sender.send_bulk_sms(phone_numbers, message)
print(json.dumps(result, indent=2))
print()

# Example 3: Validate phone numbers
print("=== Example 3: Validate Phone Numbers ===")
test_numbers = [
    "01234567890",
    "+8801234567890",
    "880-1234-567890",
    "1234567890",  # Invalid
    "+1-800-123-4567"  # Invalid (US number)
]

for num in test_numbers:
    is_valid = sender._validate_bd_number(num)
    print(f"{num}: {'Valid' if is_valid else 'Invalid'}")
print()

# Example 4: Check balance
print("=== Example 4: Check Balance ===")
balance_result = sender.check_balance()
print(json.dumps(balance_result, indent=2))
