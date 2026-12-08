
# WebCheck 🔍

A Python-based website security checker that helps users inspect basic website security configurations.

WebCheck is an educational open-source project designed to help beginners understand website security through simple checks.

## Features

- **HTTPS Checker:** Checks HTTPS connectivity and HTTP response status.
- **Security Headers Checker:** Inspects common HTTP security headers.
- **SSL Certificate Checker:** Displays certificate issuer and expiration information.
- **DNS Checker:** Resolves domain names into IP addresses.
- **Security Header Coverage:** Calculates the percentage of configured headers detected.

## Technologies Used

- Python
- Requests
- Socket
- SSL
- Git and GitHub

## Project Structure

```text
WebCheck/
│
├── webcheck.py
├── https_checker.py
├── headers_checker.py
├── ssl_checker.py
├── domain_checker.py
├── main.py
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/TirupatiNaidu08/WebCheck.git
```

### 2. Enter the project directory

```bash
cd WebCheck
```

### 3. Install dependencies

```bash
python -m pip install requests
```

## Usage

Run the main application:

```bash
python webcheck.py
```

Select a checker from the menu and enter the website URL or domain when prompted.

## Security Notice

WebCheck is an educational project and provides basic security configuration checks.

- Only test websites you own or have permission to assess.
- A missing security header does not automatically mean a website is vulnerable.
- Header coverage is not a complete security rating.
- WebCheck is not a replacement for a professional security audit.

## Contributing

Contributions, bug reports, suggestions, and improvements are welcome.

If you want to contribute:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Test your changes.
5. Submit a pull request.

## License

License information will be added in a future update.

---

**WebCheck** — Learning website security one check at a time.
- JSON security report generation
- Automated unit testing
- GitHub Actions continuous integration

## License

WebCheck is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.
- URL validation and malformed input detection
- Domain hostname extraction
- Automated tests for URL validation