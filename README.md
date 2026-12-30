# Password Security Analyzer

A Python-based project developed to explore password security, password strength evaluation, and secure coding practices.

# Overview
Evaluates user-entered passwords, analyzing several characteristics, including length, character variety, and whether the password appears on a list of commonly used passwords. It combines these checks into a numerical score and gives recommendations to help users identify potential weaknesses.

# Features
- Password Length: Evaluates password length and assigns a corresponding rating.
- Character Composition: Identifies uppercase letters, lowercase letters, numbers, and special characters.
- Security Scoring: Generates a score from 0-100 based on password characteristics.
- Entropy Estimation: Calculates theoretical password entropy to explore how character variety and length affect the number of possible combinations.
- Security Recommendations: Provides feedback based on identified password weaknesses.
- Automated Testing: Uses Python's unittest to test password analysis functionality.
- Hidden Input: Uses Python's getpass module to prevent passwords from being displayed while entered in the terminal.

# Running the Project
Requirements: Python installed

1. Clone the repository:

git clone [YOUR REPOSITORY URL]

2. Navigate to the project directory:

cd password-security-analyzer

3. Run the analyzer:

python3 analyzer.py

4. Enter a password when prompted to receive your analysis.

# Running Tests

To execute the automated tests, run:

python3 -m unittest test_analyzer.py

# Limitations
Security scores and entropy calculations are simplified estimates and should not be treated as definitive measures of password security.
