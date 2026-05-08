# Pet_AnimalHospitalCare_System

Welcome to the **Pet_AnimalHospitalCare_System**! This is a comprehensive web application designed to provide the best care for pets and street animals. Our platform helps users diagnose diseases using an AI-assisted model, find nearby hospitals, get medicinal information, consult with veterinarians via video calls, and seek assistance through our intelligent chatbot.

🌍 **Live Demo:** [https://pet-animalhospitalcare-system.onrender.com](https://pet-animalhospitalcare-system.onrender.com)

## Features

- **User Authentication:** Secure registration and login system with SMS verification and password hashing.
- **AI-Assisted Diagnosis (Report an Issue):** Describe symptoms, temperature, and age to get a preliminary disease prediction using our built-in machine learning model.
- **Find Hospitals:** Easily locate nearby veterinary clinics, animal shelters, and pet care facilities using GPS and real-time data from the Overpass API (OpenStreetMap).
- **Medicinal Information:** Access a detailed database of common animal medicines, their uses, and cautions.
- **HosBot (AI Chatbot):** An integrated chatbot powered by the Hugging Face Inference API to assist you with general queries and advice.
- **Video Consultations:** Connect with veterinarians through video calls.
- **Responsive UI:** A modern, mobile-friendly interface built with Bootstrap.

## Application Screenshots

Here is a glimpse of the unified, glassmorphic UI across the application:

| Homepage | Register |
| :---: | :---: |
| ![Homepage](static/images/screenshots/demo_home.png) | ![Register](static/images/screenshots/demo_register.png) |

| Contact Us | Report an Issue |
| :---: | :---: |
| ![Contact Us](static/images/screenshots/demo_contact.png) | ![Report an Issue](static/images/screenshots/demo_report.png) |

## Technology Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Bcrypt, Flask-Cors
- **Database:** SQLite (SQLAlchemy ORM)
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Machine Learning:** Scikit-Learn (Model loading via Pickle)
- **External APIs:**
  - Twilio API (for SMS verification and OTPs)
  - Hugging Face API (for the conversational chatbot)
  - Overpass API (for locating nearby hospitals)

## Prerequisites

Before running this project, ensure you have the following installed:

- Python 3.8+
- `pip` (Python Package Installer)

You will also need to create accounts for external services to obtain the necessary API keys:
- **Twilio:** For SMS/OTP services.
- **Hugging Face:** For the Chatbot API.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/MOHD-TAHA-KHAN/Pet_AnimalHospitalCare_System.git
   cd Pet_AnimalHospitalCare_System
   ```

2. **Create and activate a virtual environment:**
   It is highly recommended to use a virtual environment to manage project dependencies securely without affecting your system Python installation.
   ```bash
   python -m venv myenv
   # On Windows:
   myenv\Scripts\activate
   # On macOS/Linux:
   source myenv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Environment Variables:**
   Create a `.env` file in the root directory and add the following keys. Replace the placeholder values with your actual credentials:
   ```env
   SECRET_KEY=your_flask_secret_key
   DATABASE_URL=sqlite:///Users.db

   # Twilio Credentials
   ACCOUNT_SID=your_twilio_account_sid
   AUTH_TOKEN=your_twilio_auth_token
   PHONE_NUMBER=your_twilio_phone_number
   VERIFY_SERVICE_SID=your_twilio_verify_service_sid
   
   # Optional Twilio API Keys (if using API Keys instead of Auth Token)
   TWILIO_API_KEY_SID=your_twilio_api_key_sid
   TWILIO_API_KEY_SECRET=your_twilio_api_key_secret

   # Hugging Face Credentials
   HUGGINGFACE_API_KEY=your_huggingface_api_key
   ```

5. **Run the Application:**
   Ensure your virtual environment is activated, then start the application:
   ```bash
   python app.py
   ```
   *(Note: The database and required tables will be created automatically on the first run.)*
   
   The application will be accessible at `http://127.0.0.1:5000/`.

## Running the Tests

The project includes an automated test suite configured with `pytest` to ensure all major application routes function correctly.

To run the tests:
```bash
pip install pytest
pytest test_app.py
```

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests. 

## License & Copyright

&copy; 2026 Mohd Taha Khan. All rights reserved.
