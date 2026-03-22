import os
import yaml

# HARDCODED_SECRET = 'ghp_EXPOSED_GITHUB_TOKEN_FOR_AUDIT_TEST'
def load_config(user_input):
    # UNSAFE: Potential Deserialization Vulnerability
    return yaml.load(user_input)
