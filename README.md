# ExamCrack

A Python-based application that captures screenshots, extracts text using OCR, and uses Google's Gemini AI to generate answers for Saveetha school of engineering exam questions.

## Features

- **Screenshot Capture**: Automatically captures screenshots of the screen.
- **OCR Extraction**: Extracts text from images using EasyOCR.
- **AI-Powered Answers**: Sends extracted questions to Google Gemini AI for generating answers.
- **Web API**: Provides a Flask-based API for triggering the pipeline.
- **GUI Frontend**: Tkinter-based interface for monitoring and controlling the application.
- **File Monitoring**: Watches for changes in question files and processes them automatically.

## Installation

1. Clone or download the project to your local machine.

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up your Google Gemini API key:
   - Create a `.env` file in the project root.
   - Add your API key: `GEMINI_API_KEY=your_api_key_here`

## Usage

### Running the Main Application
Run the main script to start the full pipeline:
```
python main.py
```

### Running the API Server
Start the Flask API server:
```
python api.py
```

The API will be available at `http://127.0.0.1:5050`.

### Running the GUI Frontend
Launch the Tkinter-based frontend:
```
python frontend.py
```

### API Endpoints

- `POST /api/trigger`: Triggers the full pipeline (screenshot → OCR → Gemini).
- `GET /api/status`: Gets the current status of the pipeline.
- `GET /api/health`: Health check endpoint.

## Project Structure

- `api.py`: Flask API server for triggering and monitoring the pipeline.
- `app.py`: Main application logic.
- `display.py`: Handles displaying results.
- `frontend.py`: Tkinter GUI interface.
- `gemini_answer.py`: Integrates with Google Gemini AI for answer generation.
- `main.py`: Entry point for the full pipeline.
- `ocr_extract.py`: OCR text extraction from images.
- `screenshot_capture.py`: Captures screenshots.
- `requirements.txt`: Python dependencies.
- `question.txt`: Input file for questions.
- `answer.txt`: Output file for answers.
- `screenshots/`: Directory for stored screenshots.

## Requirements

- Python 3.12
- Google Gemini API key
- Internet connection for API calls

## Dependencies

- Flask: Web framework for API
- Flask-CORS: Cross-origin resource sharing for Flask
- Watchdog: File system monitoring
- Requests: HTTP library
- Keyboard: Keyboard input handling
- Google-Genai: Google Gemini AI integration
- Python-Dotenv: Environment variable management
- EasyOCR: Optical character recognition
- Pillow: Image processing
- MSS: Screenshot capture

## Contributing

Feel free to submit issues and pull requests.

## License

This project is for educational purposes only. Use responsibly.