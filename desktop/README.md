# JSON Formatter Desktop Application

A beautiful and feature-rich desktop application for formatting, validating, and manipulating JSON data. Built with Python and tkinter with a modern, clean interface.

## Features

- **JSON Formatting**: Beautify JSON with proper indentation
- **JSON Minification**: Remove all whitespace for compact output
- **JSON Validation**: Check if JSON syntax is valid
- **Python Dictionary Support**: Handle Python dict/list literals
- **Format Detection**: Automatically detect input format (JSON vs Python)
- **Python Conversion**: Convert JSON to Python dictionary format
- **File Operations**: Load JSON/Python files and save formatted output
- **Clipboard Support**: Copy formatted output to clipboard
- **Auto-formatting**: Automatically format content when pasted
- **Keyboard Shortcuts**: Quick access to all features
- **Modern UI**: Clean, minimalistic design with professional styling
- **Editable Output**: Modify formatted output directly in the application
- **Full-Screen Mode**: View output in full-screen mode for better readability
- **Output Format Toggle**: Switch between JSON and Python object output
- **Line Numbers**: Display line numbers for better code navigation
- **Resizable Window**: Adjust window size to your preference

## Requirements

- Python 3.6 or higher
- tkinter (included with Python installation)

## Installation

1. Ensure Python is installed on your system
2. Navigate to the desktop directory
3. No additional dependencies required

## Usage

### Running the Application

**Option 1: Using the batch file (Windows)**
```cmd
run.bat
```

**Option 2: Direct Python execution**
```cmd
python main.py
```

### Interface Overview

The application features a clean, modern layout with enhanced functionality:

- **Top Panel**: Input area for JSON data with line numbers
- **Action Bar**: Format, minify, validate, and conversion options
- **Output Panel**: Editable formatted output with format toggle and full-screen mode
- **Status Bar**: Real-time status updates and feedback

### Features in Detail

#### Input Section
- **Text Area with Line Numbers**: Paste or type your JSON with line number display
- **Clear Input**: Remove all content from input area
- **Load File**: Open and load JSON from a file
- **Detect Format**: Automatically identify input format

#### Action Buttons
- **Format JSON**: Beautify JSON with 2-space indentation
- **Minify JSON**: Remove all whitespace for compact output
- **Validate JSON**: Check JSON syntax validity
- **To Python Dict**: Convert JSON to Python dictionary format
- **Copy Output**: Copy formatted output to clipboard
- **Save Output**: Save formatted output to a file

#### Output Section
- **Editable Display**: Modify formatted output directly
- **Output Format Toggle**: Switch between JSON and Python object formats
- **Full-Screen Mode**: View output in full-screen for better readability
- **Line Numbers**: Navigate code with line number display
- **Syntax Highlighting**: Clean, readable formatting

### Modern UI Features

#### Styling
- **Clean Design**: Minimalistic, professional appearance
- **Modern Colors**: Subtle grays and blues for optimal readability
- **Typography**: Segoe UI for UI elements, Consolas for code
- **Button Styles**: Different styles for different action types (Primary, Secondary, Success, Warning)

#### Enhanced Functionality
- **Editable Output**: Click and edit formatted content directly
- **Full-Screen Mode**: Press F11 or click "Full Screen" button to maximize output view
- **Format Toggle**: Radio buttons to switch between JSON and Python output formats
- **Line Numbers**: Automatic line numbering for both input and output areas
- **Keyboard Navigation**: ESC key to exit full-screen mode

### Keyboard Shortcuts

- `Ctrl+F`: Format JSON
- `Ctrl+M`: Minify JSON
- `Ctrl+V`: Validate JSON
- `Ctrl+P`: Convert to Python Dict
- `Ctrl+D`: Detect Format
- `Ctrl+C`: Copy output to clipboard
- `Ctrl+S`: Save output to file
- `Ctrl+L`: Load file
- `F11`: Toggle full-screen mode
- `ESC`: Exit full-screen mode

### Supported Operations

1. **Format JSON**: Converts any valid JSON or Python dict to properly indented, readable format
2. **Minify JSON**: Removes all unnecessary whitespace for compact storage
3. **Validate JSON**: Checks syntax and reports any errors
4. **Python Dictionary Support**: Handles Python dict/list literals with proper formatting
5. **Format Detection**: Automatically detects whether input is JSON or Python format
6. **Python Conversion**: Converts JSON to properly formatted Python dictionary
7. **File I/O**: Load from and save to JSON/Python files with format-aware extensions
8. **Clipboard Integration**: Easy copying of formatted output
9. **Output Format Switching**: Toggle between JSON and Python object representations
10. **Full-Screen Viewing**: Maximize output area for better readability

## Error Handling

The application provides comprehensive error handling:

- **Invalid JSON**: Clear error messages with specific syntax issues
- **File Operations**: Graceful handling of file read/write errors
- **User Feedback**: Status bar updates and message boxes for all operations
- **Format Validation**: Real-time format detection and validation

## Styling and Design

The application uses a modern, clean design with:

- **Color Scheme**: Professional palette with subtle grays (#fafafa, #2d3748) and blues (#4299e1)
- **Typography**: Segoe UI for interface elements, Consolas for code display
- **Layout**: Responsive grid-based design with proper spacing
- **Visual Feedback**: Hover effects, status indicators, and clear button styling
- **Accessibility**: High contrast colors and readable fonts

## Technical Details

- **Framework**: tkinter with ttk widgets for modern appearance
- **Custom Components**: LineNumberedText widget for code editing with line numbers
- **JSON Processing**: Python's built-in json module with ast.literal_eval for Python literals
- **File Encoding**: UTF-8 support for international characters
- **Cross-platform**: Works on Windows, macOS, and Linux
- **State Management**: Tracks output format and full-screen state

## Advanced Features

### Line Numbered Text Widget
- **Custom Implementation**: Built-in line number display
- **Synchronized Scrolling**: Line numbers scroll with content
- **Real-time Updates**: Line numbers update as you type
- **Visual Separation**: Clear distinction between line numbers and content

### Full-Screen Mode
- **Toggle Functionality**: Enter/exit full-screen with button or F11 key
- **Layout Preservation**: Remembers original layout for restoration
- **Keyboard Exit**: ESC key to return to normal view
- **Status Updates**: Clear indication of full-screen state

### Output Format Toggle
- **Radio Button Interface**: Easy switching between JSON and Python formats
- **Real-time Conversion**: Instant format switching without re-parsing
- **Format-aware Saving**: Automatic file extension selection based on format
- **State Persistence**: Remembers selected format during session

## Troubleshooting

### Common Issues

1. **Python not found**: Ensure Python is installed and in your system PATH
2. **tkinter missing**: Install Python with tkinter support (usually included by default)
3. **File permission errors**: Ensure you have write permissions in the target directory
4. **Display issues**: Ensure your system supports the required fonts (Segoe UI, Consolas)

### Getting Help

If you encounter issues:
1. Check the status bar for error messages
2. Ensure your JSON is valid syntax
3. Verify file paths and permissions
4. Try exiting and re-entering full-screen mode if display issues occur

## Development

The application is built with modular design principles:

- **Main Class**: `JSONFormatterApp` handles all UI and logic
- **Custom Widgets**: `LineNumberedText` for enhanced text editing
- **Method Organization**: Clear separation of concerns
- **Error Handling**: Comprehensive try-catch blocks
- **Code Comments**: Detailed documentation for all functions
- **State Management**: Proper handling of application state

## License

This project is open source and available under the MIT License. 