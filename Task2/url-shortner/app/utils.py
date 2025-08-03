import random
import string
import re

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def is_valid_url(url):
    regex = re.compile(
        r'^(https?://)?'   # http:// or https://
        r'([a-zA-Z0-9.-]+)'  # domain...
        r'(\.[a-zA-Z]{2,6})'  # .com, .org, etc.
        r'(/[\w./-]*)*$',    # path
        re.IGNORECASE
    )
    return re.match(regex, url) is not None
