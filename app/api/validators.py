"""Request validation for webhook endpoints."""
import logging
from decouple import config
from twilio.request_validator import RequestValidator

logger = logging.getLogger(__name__)


def validate_whatsapp_webhook(request_data: dict) -> tuple[bool, str]:
    """
    Validate WhatsApp webhook request.
    
    Args:
        request_data: Request form data
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check required fields
    required_fields = ['From', 'Body']
    
    for field in required_fields:
        if field not in request_data:
            logger.warning(f"Missing required field: {field}")
            return False, f"Missing required field: {field}"
    
    # Validate phone number format
    from_number = request_data.get('From', '')
    if not from_number or len(from_number) < 10:
        logger.warning(f"Invalid phone number: {from_number}")
        return False, "Invalid phone number"
    
    # Validate message body
    message_body = request_data.get('Body', '').strip()
    if not message_body:
        logger.warning("Empty message body")
        return False, "Empty message body"
    
    return True, ""


def validate_request_origin(request_obj) -> bool:
    """
    Verify the Twilio signature, so only Twilio can post messages.

    Set PUBLIC_WEBHOOK_URL when a proxy changes the address Flask sees.
    """
    auth_token = config('TWILIO_AUTH_TOKEN', default='')
    if not auth_token:
        logger.error("TWILIO_AUTH_TOKEN is not set: rejecting webhook request")
        return False
    url = config('PUBLIC_WEBHOOK_URL', default='') or request_obj.url
    signature = request_obj.headers.get('X-Twilio-Signature', '')
    return RequestValidator(auth_token).validate(url, request_obj.form.to_dict(), signature)
