# PDF Converter

A simple web application that converts PDF files to various formats including Word documents, images, and plain text.

## Features

- **PDF to Word (.docx)**: Convert PDF files to editable Word documents
- **PDF to Images (.png)**: Extract each page as a separate PNG image
- **PDF to Text (.txt)**: Extract plain text content from PDF files
- **Web Interface**: Clean, modern web interface for easy file uploads
- **Docker Support**: Containerized application for easy deployment

## Requirements

- Python 3.11+
- Flask
- pdf2docx
- PyMuPDF (fitz)
- Werkzeug

## Installation

### Local Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd pdf2word
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to `http://localhost:5000`

### Docker Setup

1. Build the Docker image:
   ```bash
   docker build -t pdf-converter .
   ```

2. Run the container:
   ```bash
   docker run -p 5000:5000 pdf-converter
   ```

3. Access the application at `http://localhost:5000`

## Usage

1. **Upload PDF**: Click "Choose File" and select your PDF document
2. **Select Format**: Choose your desired output format:
   - **Word (.docx)**: For editable documents
   - **Images (.png)**: For image extraction (downloads first page as demo)
   - **Plain Text (.txt)**: For text-only content
3. **Convert**: Click the "Convert" button
4. **Download**: The converted file will automatically download

## File Structure

```
pdf2word/
├── app.py              # Main Flask application
├── Dockerfile          # Docker configuration
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Web interface template
├── uploads/           # Temporary PDF storage (auto-created)
└── outputs/           # Converted files storage (auto-created)
```

## API Endpoints

- `GET /` - Serves the web interface
- `POST /` - Handles file upload and conversion

### POST Request Format

- **Content-Type**: `multipart/form-data`
- **Parameters**:
  - `file`: PDF file (required)
  - `format`: Output format - "docx", "images", or "txt" (required)

## Technical Details

### Supported Formats

| Input | Output | Library Used | Notes |
|-------|--------|--------------|-------|
| PDF | DOCX | pdf2docx | Preserves formatting and layout |
| PDF | PNG | PyMuPDF | Extracts each page as separate image |
| PDF | TXT | PyMuPDF | Plain text extraction |

### Dependencies

- **Flask**: Web framework for the application
- **pdf2docx**: PDF to Word conversion
- **PyMuPDF (fitz)**: PDF processing for images and text extraction
- **Werkzeug**: Secure filename handling

## Configuration

The application runs on:
- **Host**: `0.0.0.0` (all interfaces)
- **Port**: `5000`
- **Debug Mode**: Enabled (disable for production)

## Limitations

- For image conversion, currently only returns the first page as a demo
- Temporary files are stored locally (consider cleanup for production)
- No authentication or rate limiting implemented

## Development

To modify the application:

1. **Frontend**: Edit `templates/index.html` for UI changes
2. **Backend**: Modify `app.py` for functionality changes
3. **Dependencies**: Update `requirements.txt` for new packages

## Production Considerations

For production deployment, consider:

- Disabling Flask debug mode
- Implementing file cleanup mechanisms
- Adding authentication and rate limiting
- Using a production WSGI server (e.g., Gunicorn)
- Setting up proper logging
- Implementing file size limits

## License

This project is open source. Please check the license file for details.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.
