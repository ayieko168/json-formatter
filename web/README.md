# JSON Formatter Web Application

A modern, responsive web application for formatting, validating, and manipulating JSON data. Built with Flask and modern web technologies.

## Features

- **JSON Formatting**: Beautify JSON with proper indentation
- **JSON Minification**: Remove all whitespace for compact output
- **JSON Validation**: Check if JSON syntax is valid
- **Python Dictionary Support**: Handle Python dict/list literals
- **Format Detection**: Automatically detect input format (JSON vs Python)
- **Python Conversion**: Convert JSON to Python dictionary format
- **JSON Extraction**: Extract valid JSON from mixed text content
- **Real-time Processing**: Fast API-based processing
- **Modern UI**: Beautiful, responsive design with animations
- **Sample Data**: Built-in sample JSON and Python data for testing
- **Keyboard Shortcuts**: Quick access to all features
- **Copy to Clipboard**: Easy copying of formatted output
- **Mobile Responsive**: Works on all device sizes

## Requirements

- Python 3.6 or higher
- Flask 2.3.3 or higher

## Installation

1. Ensure Python is installed on your system
2. Navigate to the web directory
3. Install dependencies (automatically handled by run.bat)

## Usage

### Running the Application

**Option 1: Using the batch file (Windows)**
```cmd
run.bat
```

**Option 2: Manual installation and execution**
```cmd
pip install -r requirements.txt
python app.py
```

The application will start and be available at `http://localhost:5000`

### Interface Overview

The web application features a modern, single-page interface:

- **Header**: Application title and description
- **Sample Data Section**: Quick access to test data
- **Input Section**: Large text area for JSON input
- **Action Buttons**: Format, minify, validate, and extract options
- **Output Section**: Display area for formatted results
- **Status Bar**: Real-time feedback and error messages
- **Features Section**: Overview of available functionality

### Features in Detail

#### Sample Data
- **Simple Object**: Basic JSON object for testing
- **Complex Object**: Nested JSON with various data types
- **Array**: JSON array example
- **Invalid JSON**: Example with syntax errors

#### Input Section
- **Large Text Area**: Comfortable space for pasting or typing JSON
- **Clear Button**: Remove all input content
- **Auto-formatting**: Automatically formats valid JSON on paste

#### Action Buttons
- **Format JSON**: Beautify JSON with 2-space indentation
- **Minify JSON**: Remove all whitespace for compact output
- **Validate JSON**: Check JSON syntax validity
- **Extract JSON**: Find and extract valid JSON from mixed text
- **Copy Output**: Copy formatted output to clipboard

#### Output Section
- **Read-only Display**: Shows formatted JSON results
- **Syntax Highlighting**: Clean, readable formatting
- **Responsive Design**: Adapts to different screen sizes

### API Endpoints

The application provides RESTful API endpoints:

- `POST /api/format` - Format JSON with indentation
- `POST /api/minify` - Minify JSON by removing whitespace
- `POST /api/validate` - Validate JSON syntax
- `POST /api/convert-to-python` - Convert to Python dictionary format
- `POST /api/detect-format` - Detect input format (JSON vs Python)
- `POST /api/extract` - Extract JSON from text

### Keyboard Shortcuts

- `Ctrl+F`: Format JSON
- `Ctrl+M`: Minify JSON
- `Ctrl+V`: Validate JSON
- `Ctrl+P`: Convert to Python Dict
- `Ctrl+D`: Detect Format
- `Ctrl+C`: Copy output to clipboard

### Supported Operations

1. **Format JSON**: Converts any valid JSON or Python dict to properly indented, readable format
2. **Minify JSON**: Removes all unnecessary whitespace for compact storage
3. **Validate JSON**: Checks syntax and reports any errors
4. **Python Dictionary Support**: Handles Python dict/list literals with proper formatting
5. **Format Detection**: Automatically detects whether input is JSON or Python format
6. **Python Conversion**: Converts JSON to properly formatted Python dictionary
7. **Extract JSON**: Finds and extracts valid JSON from text containing other content
8. **Copy to Clipboard**: Easy copying of formatted output

## Error Handling

The application provides comprehensive error handling:

- **Invalid JSON**: Clear error messages with specific syntax issues
- **Network Errors**: Graceful handling of API request failures
- **User Feedback**: Real-time status updates and error notifications
- **Loading States**: Visual feedback during processing

## Styling and Design

The application uses modern web design principles:

- **Color Scheme**: Professional gradient backgrounds and clean whites
- **Typography**: Segoe UI and Consolas fonts for optimal readability
- **Layout**: Responsive grid-based design with flexbox
- **Animations**: Smooth hover effects and transitions
- **Icons**: Font Awesome icons for visual clarity

## Technical Details

- **Backend**: Flask web framework
- **Frontend**: Vanilla JavaScript with modern ES6+ features
- **Styling**: CSS3 with gradients, animations, and responsive design
- **JSON Processing**: Python's built-in json module
- **API Design**: RESTful endpoints with JSON responses
- **Error Handling**: Comprehensive try-catch blocks and user feedback

## Development

The application is built with clean, modular architecture:

- **Flask App**: Main application with route handlers
- **JSONFormatter Class**: Core JSON processing utilities
- **HTML Template**: Single-page application with embedded JavaScript
- **CSS Styling**: Comprehensive styles with responsive design
- **JavaScript**: Modern ES6+ code with async/await patterns

## Deployment

The application can be deployed to various platforms:

- **Local Development**: Run with `python app.py`
- **Production Server**: Use WSGI server like Gunicorn
- **Cloud Platforms**: Deploy to Heroku, AWS, or similar services
- **Docker**: Containerize for easy deployment

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py` or stop other services
2. **Flask not installed**: Run `pip install -r requirements.txt`
3. **Python not found**: Ensure Python is installed and in PATH
4. **CORS issues**: The app runs locally, so CORS shouldn't be an issue

### Getting Help

If you encounter issues:
1. Check the browser console for JavaScript errors
2. Verify the Flask server is running
3. Check the status bar for error messages
4. Ensure your JSON is valid syntax

## Browser Compatibility

The application works on all modern browsers:
- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## Performance

- **Fast Processing**: JSON operations complete in milliseconds
- **Responsive UI**: Smooth animations and interactions
- **Efficient API**: Minimal network overhead
- **Optimized Assets**: Compressed CSS and efficient JavaScript

## Security

- **Input Validation**: All JSON input is validated before processing
- **Error Handling**: Secure error messages without exposing system details
- **XSS Protection**: Proper output encoding and sanitization
- **CSRF Protection**: Built-in Flask security features

## License

This project is open source and available under the MIT License. 