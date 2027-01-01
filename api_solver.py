
import requests
import os


# ============================================================
# API CONFIGURATION
# ============================================================



API_URL = os.getenv("API_URL", "http://localhost:3000")
REQUEST_TIMEOUT = 5


# ============================================================
# CLASS: APISolver
# ============================================================

class APISolver:
    """
    Automates the multi-step API authentication workflow.

    Workflow:
        1. Request an authentication token.
        2. Verify the token and retrieve the secret.
        3. Submit the token and secret to retrieve the flag.
    """

    def __init__(self):
        """Initialize the API URL, HTTP session and credentials."""

        self.api_url = API_URL
        self.session = requests.Session()

        self.token = None
        self.secret = None

    # --------------------------------------------------------
    # STEP 1: GET AUTHENTICATION TOKEN
    # --------------------------------------------------------

    def get_token(self):
        """
        Request a temporary authentication token.

        Returns:
            str: The authentication token.
        """

        url = f"{self.api_url}/api/token"

        response = self.session.post(
            url,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()

        data = response.json()

        # Validate the API response.
        if not isinstance(data, dict):
            raise ValueError("Token response must be a JSON object.")

        token = data.get("token")

        if not isinstance(token, str) or not token.strip():
            raise ValueError("API did not return a valid token.")

        self.token = token

        print("[+] Token received")

        return self.token

    # --------------------------------------------------------
    # STEP 2: VERIFY TOKEN AND GET SECRET
    # --------------------------------------------------------

    def verify_token(self):
        """
        Verify the authentication token.

        Sends the token using Bearer authentication.

        Returns:
            str: The secret returned by the API.
        """

        if not self.token:
            raise ValueError("Cannot verify token: no token is available.")

        url = f"{self.api_url}/api/verify"

        headers = {
            "Authorization": f"Bearer {self.token}"
        }

        response = self.session.post(
            url,
            headers=headers,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()

        data = response.json()

        # Validate the response structure and verification status.
        if not isinstance(data, dict):
            raise ValueError(
                "Verification response must be a JSON object."
            )

        if data.get("status") != "verified":
            raise ValueError(
                "Token verification was not successful."
            )

        secret = data.get("secret")

        if not isinstance(secret, str) or not secret.strip():
            raise ValueError("API did not return a valid secret.")

        self.secret = secret

        return self.secret

    # --------------------------------------------------------
    # STEP 3: CLAIM THE FLAG
    # --------------------------------------------------------

    def claim_flag(self):
        """
        Submit the verified token and secret to retrieve the flag.

        Returns:
            str: The flag returned by the API.
        """

        if not self.token:
            raise ValueError("Cannot claim flag: no token is available.")

        if not self.secret:
            raise ValueError("Cannot claim flag: no secret is available.")

        url = f"{self.api_url}/api/flag"

        headers = {
            "Authorization": f"Bearer {self.token}"
        }

        payload = {
            "secret": self.secret
        }

        response = self.session.post(
            url,
            headers=headers,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()

        data = response.json()

        # Validate the API response.
        if not isinstance(data, dict):
            raise ValueError("Flag response must be a JSON object.")

        flag = data.get("flag")

        if not isinstance(flag, str) or not flag.strip():
            raise ValueError("API did not return a valid flag.")

        return flag

    # --------------------------------------------------------
    # RUN COMPLETE API WORKFLOW
    # --------------------------------------------------------

    def run(self):
        """
        Execute all three API steps in the correct order.

        The flag request follows verification immediately because
        the API has a short claim deadline.

        Always closes the HTTP session when finished.
        """

        try:
            self.get_token()
            self.verify_token()

            # Claim the flag immediately after verification.
            flag = self.claim_flag()

            print("\n[SUCCESS] Flag retrieved!")
            print(flag)

        # Handle invalid JSON and unexpected response data.
        except (KeyError, ValueError, TypeError) as error:
            print("\n[ERROR] Unexpected API response or workflow:")
            print(error)

        # Handle network, connection, timeout and HTTP errors.
        except requests.exceptions.RequestException as error:
            print("\n[ERROR] API communication failed:")
            print(error)

            response = getattr(error, "response", None)

            if response is not None:
                try:
                    print("Server response:", response.json())
                except ValueError:
                    print("Server response:", response.text)

        finally:
            self.session.close()


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    solver = APISolver()
    solver.run()
