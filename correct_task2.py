import re


def count_valid_emails(emails: list[str]) -> int:
    """
    Count the number of valid email addresses in the input list.
    
    Args:
        emails: List of strings to validate as email addresses
        
    Returns:
        int: Number of valid email addresses found
        
    Raises:
        TypeError: If emails is not a list
    """
    if not isinstance(emails, list):
        raise TypeError("emails must be a list")
    
    # Basic email regex pattern - matches most common email formats
    # Requires: alphanumeric chars + some special chars before @, 
    # domain with at least one dot, and valid TLD
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    valid_email_count = 0
    
    for email in emails:
        # Skip non-string entries silently (as per "safely ignores invalid entries")
        if isinstance(email, str) and re.match(email_pattern, email):
            valid_email_count += 1
    
    return valid_email_count
