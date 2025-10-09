def check_url_safety(url):
    """
    Checks a user-provided string for common URL safety indicators and specific values.
    """
    # 1. Clean up and handle blank input immediately
    url = url.strip()  # Remove leading/trailing spaces

    if not url:
        return 'How a URL can be blank? Forgot to type?'
    
    # 2. Check for the more specific/secure protocol first
    # Using .startswith() is more accurate than 'in' for protocols
    if url.startswith('https://'):
        return 'somehow safer (HTTPS protocol found)'
    
    # 3. Check for the less secure protocol
    elif url.startswith('http://'):
        return 'not safe URL (HTTP protocol found)'
    
    # 4. Check for the specific exact URL
    elif url == 'cybercloud.guru':
        return 'aha cybercloud guru found'
    
    # 5. Default case for inputs without a protocol
    else:
        return 'Here is your input: ' + url

# Example Usage:
user_input = input("Enter your website: ")
result = check_url_safety(user_input)
print(result)

# print(check_url_safety("https://google.com"))
# print(check_url_safety("http://insecure.net"))
# print(check_url_safety("cybercloud.guru"))
# print(check_url_safety(" "))
# print(check_url_safety("example.com"))