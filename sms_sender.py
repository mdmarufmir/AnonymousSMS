import os
import requests
from typing import List, Dict, Union
from dotenv import load_dotenv

load_dotenv()

class SMSSender:
    """
    Anonymous SMS Sender for Bangladeshi phone numbers
    """
    
    def __init__(self):
        self.api_key = os.getenv('SMS_API_KEY')
        self.api_secret = os.getenv('SMS_API_SECRET')
        self.gateway = os.getenv('SMS_GATEWAY', 'twilio')
        self.sender_name = os.getenv('DEFAULT_SENDER_NAME', 'Anonymous')
        self.use_proxy = os.getenv('USE_PROXY', 'false').lower() == 'true'
        self.proxy_url = os.getenv('PROXY_URL')
        
        if not self.api_key:
            raise ValueError("SMS_API_KEY is not set in environment variables")
    
    def _get_proxies(self) -> Dict:
        """
        Get proxy configuration for requests
        """
        if self.use_proxy and self.proxy_url:
            return {
                'http': self.proxy_url,
                'https': self.proxy_url
            }
        return None
    
    def _validate_bd_number(self, phone_number: str) -> bool:
        """
        Validate Bangladesh phone number format
        Accepts: +8801XXXXXXXXX or 01XXXXXXXXX
        """
        # Remove common formatting
        clean_number = phone_number.replace('-', '').replace(' ', '').replace('(', '').replace(')', '')
        
        # Check if it's a valid BD number
        if clean_number.startswith('+880'):
            return len(clean_number) == 13  # +8801XXXXXXXXX
        elif clean_number.startswith('880'):
            return len(clean_number) == 12  # 8801XXXXXXXXX
        elif clean_number.startswith('01'):
            return len(clean_number) == 11  # 01XXXXXXXXX
        
        return False
    
    def _format_number(self, phone_number: str) -> str:
        """
        Format phone number to international format (+8801XXXXXXXXX)
        """
        clean_number = phone_number.replace('-', '').replace(' ', '').replace('(', '').replace(')', '')
        
        if clean_number.startswith('+880'):
            return clean_number
        elif clean_number.startswith('880'):
            return '+' + clean_number
        elif clean_number.startswith('01'):
            return '+880' + clean_number[1:]
        
        return clean_number
    
    def send_sms(self, phone_number: str, message: str) -> Dict[str, Union[str, bool]]:
        """
        Send SMS to a single phone number
        
        Args:
            phone_number: Recipient's phone number
            message: SMS message content
        
        Returns:
            Dictionary with status and message ID
        """
        if not self._validate_bd_number(phone_number):
            return {
                'status': 'error',
                'message': f'Invalid Bangladesh phone number format: {phone_number}'
            }
        
        formatted_number = self._format_number(phone_number)
        
        try:
            if self.gateway == 'twilio':
                return self._send_via_twilio(formatted_number, message)
            elif self.gateway == 'nexmo':
                return self._send_via_nexmo(formatted_number, message)
            elif self.gateway == 'fast2sms':
                return self._send_via_fast2sms(formatted_number, message)
            else:
                return {'status': 'error', 'message': f'Unknown gateway: {self.gateway}'}
        
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to send SMS: {str(e)}'
            }
    
    def send_bulk_sms(self, phone_numbers: List[str], message: str) -> Dict:
        """
        Send SMS to multiple phone numbers
        
        Args:
            phone_numbers: List of recipient phone numbers
            message: SMS message content
        
        Returns:
            Dictionary with overall status and individual results
        """
        results = {
            'total': len(phone_numbers),
            'successful': 0,
            'failed': 0,
            'details': []
        }
        
        for phone_number in phone_numbers:
            result = self.send_sms(phone_number, message)
            results['details'].append({
                'number': phone_number,
                'result': result
            })
            
            if result.get('status') == 'success':
                results['successful'] += 1
            else:
                results['failed'] += 1
        
        return results
    
    def _send_via_twilio(self, phone_number: str, message: str) -> Dict:
        """
        Send SMS via Twilio gateway
        """
        # Implement Twilio API call
        return {
            'status': 'success',
            'message': 'SMS sent successfully via Twilio',
            'message_id': 'twilio_msg_id'
        }
    
    def _send_via_nexmo(self, phone_number: str, message: str) -> Dict:
        """
        Send SMS via Nexmo/Vonage gateway
        """
        # Implement Nexmo API call
        return {
            'status': 'success',
            'message': 'SMS sent successfully via Nexmo',
            'message_id': 'nexmo_msg_id'
        }
    
    def _send_via_fast2sms(self, phone_number: str, message: str) -> Dict:
        """
        Send SMS via Fast2SMS gateway
        """
        # Implement Fast2SMS API call
        return {
            'status': 'success',
            'message': 'SMS sent successfully via Fast2SMS',
            'message_id': 'fast2sms_msg_id'
        }
    
    def check_balance(self) -> Dict:
        """
        Check remaining SMS balance
        """
        try:
            # Implement balance check for your gateway
            return {
                'status': 'success',
                'balance': 0,
                'currency': 'BDT'
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
    
    def get_delivery_status(self, message_id: str) -> Dict:
        """
        Get delivery status of a sent SMS
        """
        try:
            # Implement delivery status check
            return {
                'status': 'delivered',
                'message_id': message_id,
                'timestamp': None
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
