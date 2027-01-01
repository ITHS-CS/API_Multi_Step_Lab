# Multi-Step API Automation Tool

## 1. Project Overview

This project is a Python-based tool developed to automate a multi-step API authentication workflow.

The application communicates with a REST API, requests a temporary authentication token, verifies the token, retrieves a secret and uses the authentication credentials to obtain a protected flag.

The main purpose is to demonstrate how Python can automate API interactions efficiently while handling authentication, response validation and potential errors.

## 2. Project Objectives

The objectives of this project are to:

- Understand REST API communication using Python.
- Send HTTP POST requests using the `requests` library.
- Work with JSON request and response data.
- Implement Bearer token authentication.
- Automate a multi-step authentication process.
- Validate API responses.
- Handle HTTP errors and unexpected responses.
- Organize code using Python classes and methods.
- Understand how API automation can be applied in cybersecurity testing.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Requests | HTTP communication |
| REST API | Server communication |
| JSON | Data exchange |
| unittest.mock | Simulating API responses during testing |
| VS Code | Development environment |
| PowerShell | Command-line interface |

## 4. API Workflow

The application performs three API requests in a specific order.

### Step 1: Request an Authentication Token

**Endpoint:**

`POST /api/token`

The application sends a POST request to the API server.

The API responds with a temporary authentication token and information about the authentication workflow.

The token is stored for use in the following steps.

### Step 2: Verify the Authentication Token

**Endpoint:**

`POST /api/verify`

The application sends the token in the HTTP Authorization header using Bearer authentication.

Example:

`Authorization: Bearer <token>`

If the token is valid, the API responds with a verification status and a secret.

The application checks the verification status and validates the returned secret.

### Step 3: Retrieve the Protected Flag

**Endpoint:**

`POST /api/flag`

The application sends:

- The authentication token in the Authorization header.
- The secret in the JSON request body.

If the credentials are valid, the API returns the protected flag.

**Important:** The verification and flag-claim requests must be performed within the API's specified time limits.

## 5. Project Structure

```text
API_Multi_Step_Lab/
│
├── api_solver.py       # Main Python application
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Files excluded from Git
│
└── .vscode/            # Local VS Code settings
```

The `.vscode/` directory is excluded from Git using `.gitignore`.

## 6. Class Design

The application uses an object-oriented approach with a class named `APISolver`.

The class manages the API session, authentication token, secret and API workflow.

### Class Methods

| Method | Responsibility |
|---|---|
| `__init__()` | Initializes the API URL, HTTP session and credentials. |
| `get_token()` | Requests and validates an authentication token. |
| `verify_token()` | Verifies the token and retrieves the secret. |
| `claim_flag()` | Submits the credentials and retrieves the flag. |
| `run()` | Executes the complete workflow and handles errors. |

### Object-Oriented Design

The class approach keeps related functionality and authentication data together.

The application uses instance attributes such as:

- `self.api_url`
- `self.session`
- `self.token`
- `self.secret`

This makes the application easier to understand, maintain and extend.

## 7. Installation

### Requirements

- Python 3.13 or a compatible Python version.
- pip package manager.
- Access to the target API.
- Windows, Linux or another supported Python environment.

### Step 1: Clone the Repository

```bash
git clone https://github.com/ITHS-CS/API_Multi_Step_Lab.git
```

Navigate to the project directory:

```bash
cd API_Multi_Step_Lab
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

The current project dependency is:

```text
requests
```

## 8. Configuration

The API base URL is currently configured in `api_solver.py` using the `API_URL` variable.

Before executing the application, configure this value to point to an API server that you are authorized to access.

For public repository use, private lab addresses should not be included in the published source code.

A future improvement is to load the API URL from an environment variable instead of hardcoding it.

## 9. Execution

Run the application from the project directory:

```powershell
python api_solver.py
```

The application automatically performs the three API steps in the correct order.

There is no need to execute each API request manually.

### Example Successful Output

```text
[+] Token received

[SUCCESS] Flag retrieved!
FLAG{example_flag}
```

The actual flag depends on the API environment.

## 10. Error Handling and Response Validation

The application includes error handling and validation to prevent it from continuing with invalid authentication data or unexpected API responses.

The following situations are handled:

- Missing authentication token.
- Missing secret.
- Unsuccessful token verification.
- Invalid JSON response.
- Unexpected API response structure.
- HTTP errors.
- Network and connection errors.
- Request timeouts.

The application uses:

`response.raise_for_status()`

This method raises an exception when an HTTP response indicates an unsuccessful status code.

The application also validates returned JSON data before using it.

### Exception Handling

The `run()` method handles two main categories of errors:

**1. API response and validation errors**

Examples include invalid JSON, missing data and unsuccessful verification.

**2. HTTP communication errors**

Examples include connection failures, timeouts and unsuccessful HTTP status codes.

The HTTP session is closed in the `finally` block to ensure proper resource cleanup.

## 11. Testing

The application has been tested using both the real API and simulated API responses with Python's `unittest.mock` library.

### Test Results

| Test Scenario | Result |
|---|---|
| Complete live API workflow | Passed |
| Successful token retrieval | Passed |
| Failed token verification | Passed |
| Missing authentication token | Passed |
| Missing secret | Passed |
| Invalid JSON response | Passed |
| HTTP 500 server error | Passed |

### Testing Approach

Simulated API responses were used to test error conditions without depending on the real API server.

For example, `unittest.mock` was used to simulate:

- A failed token verification response.
- An invalid JSON response.
- An HTTP 500 server error.

This made it possible to test how individual methods respond to different API conditions.

**Note:** These scenarios were tested manually using mock objects. A dedicated automated test suite has not yet been implemented.

## 12. Limitations

The current implementation is designed for a specific multi-step API workflow and has some limitations:

- **Fixed API workflow:** The application follows predefined API endpoints.
- **No automatic retry mechanism:** Failed requests are not automatically retried.
- **Single API target:** The API base URL must be configured before execution.
- **No persistent logging:** Execution results and errors are displayed in the terminal.
- **No automated test suite:** Tests have been performed manually using mock objects.
- **No asynchronous requests:** HTTP requests are performed sequentially using the synchronous `requests` library.
- **Limited configuration:** The current version does not provide command-line options for changing application settings.

## 13. Future Improvements

The following improvements could be implemented in future versions:

1. **Environment-based configuration:** Load the API URL from environment variables instead of hardcoding it.
2. **Automated unit testing:** Implement a dedicated test suite using `unittest` or `pytest`.
3. **Retry mechanism:** Add controlled retries for temporary network failures and suitable server errors.
4. **Structured logging:** Use Python's `logging` module to record execution events and errors.
5. **Command-line arguments:** Allow users to configure the API URL and request timeout from the command line.
6. **Improved response validation:** Validate API response structures and data types consistently.
7. **Session management:** Further improve HTTP session handling and resource management.
8. **Asynchronous implementation:** Explore asynchronous API communication using `httpx` or `aiohttp`.
9. **Configuration management:** Separate application configuration from the main program logic.

## 14. Security Considerations

Security is important when working with authentication tokens, secrets and API communication.

The following practices should be considered:

- Never hardcode real authentication tokens or secrets in source code.
- Never commit sensitive credentials to a public GitHub repository.
- Use HTTPS when communicating with production APIs.
- Avoid printing sensitive authentication data in terminal output or logs.
- Configure appropriate request timeouts.
- Limit API access to authorized users and systems.
- Avoid exposing sensitive server information in error messages.
- Use environment variables or another secure configuration mechanism for sensitive settings.

## 15. Learning Outcomes

Through this project, the following Python and cybersecurity concepts were practiced:

- Python classes and methods.
- Object-oriented programming.
- HTTP POST requests.
- REST API communication.
- Bearer token authentication.
- JSON serialization and deserialization.
- API response validation.
- Exception handling.
- HTTP status codes.
- Python sessions using `requests.Session()`.
- Mock testing with `unittest.mock`.
- Automation of multi-step API workflows.

## 16. Disclaimer

This project was developed for educational purposes and authorized cybersecurity lab exercises.

Only use this tool against systems and APIs that you own or have explicit permission to test.

## 17. Project Status

**Current status:** Initial implementation completed and successfully tested against the intended lab API.

Future development will focus on automated testing, improved configuration, logging and additional error-handling capabilities.
