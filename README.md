# JSON Formatter & Beautifier

A comprehensive JSON formatting utility available in both desktop and web versions. Format, validate, minify, and beautify JSON data with ease.

## 🚀 Quick Start

### Desktop Application
```cmd
cd desktop
run.bat
```

### Web Application
```cmd
cd web
run.bat
```
Then open http://localhost:5000 in your browser

## 📁 Project Structure

```
json-formatter/
├── desktop/                 # Desktop application (tkinter)
│   ├── main.py             # Main desktop application
│   ├── run.bat             # Windows launcher
│   ├── requirements.txt    # Dependencies
│   ├── README.md          # Desktop documentation
│   └── sample.json        # Sample data for testing
├── web/                    # Web application (Flask)
│   ├── app.py             # Flask application
│   ├── run.bat            # Windows launcher
│   ├── requirements.txt   # Dependencies
│   ├── README.md         # Web documentation
│   └── templates/
│       └── index.html    # Web interface
└── README.md             # This file
```

## 🎯 Features

### Core Functionality
- **JSON Formatting**: Beautify JSON with proper indentation
- **JSON Minification**: Remove all whitespace for compact output
- **JSON Validation**: Check if JSON syntax is valid
- **Python Dictionary Support**: Handle Python dict/list literals
- **Format Detection**: Automatically detect input format (JSON vs Python)
- **Python Conversion**: Convert JSON to Python dictionary format
- **File Operations**: Load from and save to JSON/Python files
- **Clipboard Support**: Copy formatted output to clipboard

### Desktop Application
- **Native GUI**: Built with tkinter for Windows compatibility
- **Resizable Window**: Adjust window size to your preference
- **Keyboard Shortcuts**: Quick access to all features
- **Auto-formatting**: Automatically format JSON when pasted
- **Beautiful Styling**: Modern, professional interface

### Web Application
- **Modern UI**: Responsive design with animations
- **RESTful API**: Programmatic access to JSON operations
- **Sample Data**: Built-in examples for testing
- **JSON Extraction**: Extract valid JSON from mixed text
- **Mobile Responsive**: Works on all device sizes

## 🛠️ Requirements

### Desktop Version
- Python 3.6 or higher
- tkinter (included with Python)

### Web Version
- Python 3.6 or higher
- Flask 2.3.3 or higher

## 🚀 Installation & Usage

### Desktop Application

1. **Navigate to desktop directory:**
   ```cmd
   cd desktop
   ```

2. **Run the application:**
   ```cmd
   run.bat
   ```
   Or manually:
   ```cmd
   python main.py
   ```

3. **Features:**
   - Paste or type JSON in the top text area
   - Use action buttons to format, minify, or validate
   - View formatted output in the bottom text area
   - Save results to file or copy to clipboard

### Web Application

1. **Navigate to web directory:**
   ```cmd
   cd web
   ```

2. **Run the application:**
   ```cmd
   run.bat
   ```
   Or manually:
   ```cmd
   pip install -r requirements.txt
   python app.py
   ```

3. **Access the application:**
   - Open http://localhost:5000 in your browser
   - Use the modern web interface
   - Try sample data or paste your own JSON

## ⌨️ Keyboard Shortcuts

### Desktop
- `Ctrl+F`: Format JSON
- `Ctrl+M`: Minify JSON
- `Ctrl+V`: Validate JSON
- `Ctrl+P`: Convert to Python Dict
- `Ctrl+D`: Detect Format
- `Ctrl+C`: Copy output
- `Ctrl+S`: Save output
- `Ctrl+L`: Load file

### Web
- `Ctrl+F`: Format JSON
- `Ctrl+M`: Minify JSON
- `Ctrl+V`: Validate JSON
- `Ctrl+P`: Convert to Python Dict
- `Ctrl+D`: Detect Format
- `Ctrl+C`: Copy output

## 🔧 API Endpoints (Web Version)

The web application provides RESTful API endpoints:

- `POST /api/format` - Format JSON with indentation
- `POST /api/minify` - Minify JSON by removing whitespace
- `POST /api/validate` - Validate JSON syntax
- `POST /api/convert-to-python` - Convert to Python dictionary format
- `POST /api/detect-format` - Detect input format (JSON vs Python)
- `POST /api/extract` - Extract JSON from text

Example API usage:
```bash
curl -X POST http://localhost:5000/api/format \
  -H "Content-Type: application/json" \
  -d '{"json": "{\"name\":\"John\",\"age\":30}"}'
```

## 🎨 User Interface

### Desktop Application
- **Clean Layout**: Two-panel design with input and output areas
- **Professional Styling**: Modern colors and typography
- **Status Bar**: Real-time feedback and error messages
- **File Dialogs**: Native Windows file pickers
- **Responsive Design**: Adapts to window resizing

### Web Application
- **Modern Design**: Gradient backgrounds and smooth animations
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Interactive Elements**: Hover effects and visual feedback
- **Sample Data**: Quick access to test JSON examples
- **Status Indicators**: Color-coded success/error messages

## 🔍 Error Handling

Both applications provide comprehensive error handling:

- **Invalid JSON**: Clear error messages with specific syntax issues
- **File Operations**: Graceful handling of read/write errors
- **Network Errors**: Web version handles API failures gracefully
- **User Feedback**: Status updates and message boxes

## 🚀 Performance

- **Fast Processing**: JSON operations complete in milliseconds
- **Efficient Memory**: Minimal resource usage
- **Responsive UI**: Smooth interactions and animations
- **Optimized Code**: Clean, well-structured implementation

## 🔒 Security

- **Input Validation**: All JSON input is validated before processing
- **Error Handling**: Secure error messages without exposing system details
- **XSS Protection**: Web version includes proper output encoding
- **File Safety**: Desktop version validates file operations

## 🌟 Why Choose This JSON Formatter?

### Desktop Version
- **No Internet Required**: Works completely offline
- **Native Performance**: Fast, responsive desktop application
- **File Integration**: Direct file loading and saving
- **System Integration**: Native clipboard and file dialogs

### Web Version
- **Cross-Platform**: Works on any device with a web browser
- **Modern Interface**: Beautiful, responsive web design
- **API Access**: Programmatic access to JSON operations
- **Easy Sharing**: Share URLs for quick access

## 🤝 Contributing

This project is open source and welcomes contributions:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the individual README files in each directory for more details.

## 🆘 Support

If you encounter any issues:

1. Check the status bar/messages for error details
2. Ensure your JSON syntax is valid
3. Verify Python and dependencies are properly installed
4. Check the individual README files for troubleshooting tips

## 🎯 Roadmap

Future enhancements may include:
- Syntax highlighting for JSON
- Multiple indentation options
- JSON schema validation
- Batch processing capabilities
- Export to different formats
- Dark/light theme options
