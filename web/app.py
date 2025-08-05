from flask import Flask, render_template, request, jsonify
import json
import re
import ast
from typing import Dict, Any, Optional, Union

app = Flask(__name__)

class JSONFormatter:
    """JSON formatting utilities"""
    
    @staticmethod
    def parse_input(content: str) -> Union[Dict, list, None]:
        """Parse input content as either JSON or Python literal"""
        if not content.strip():
            return None
            
        # First try as JSON
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            pass
            
        # Then try as Python literal
        try:
            result = ast.literal_eval(content)
            if isinstance(result, (dict, list)):
                return result
        except (ValueError, SyntaxError):
            pass
            
        return None
    
    @staticmethod
    def analyze_input_format(content: str) -> Dict[str, Any]:
        """Analyze the format of the input content"""
        # Try to parse as JSON
        try:
            json.loads(content)
            return {
                "success": True,
                "format": "json",
                "message": "Valid JSON string detected"
            }
        except:
            pass
            
        # Try to parse as Python literal
        try:
            result = ast.literal_eval(content)
            if isinstance(result, (dict, list)):
                return {
                    "success": True,
                    "format": "python",
                    "message": "Valid Python literal (dict/list) detected"
                }
        except:
            pass
            
        # Check if it looks like Python dict syntax
        if JSONFormatter.looks_like_python_dict(content):
            return {
                "success": False,
                "format": "python_like",
                "message": "Python dict syntax detected (may need conversion)"
            }
            
        return {
            "success": False,
            "format": "unknown",
            "message": "Unknown format - could not parse as JSON or Python literal"
        }
    
    @staticmethod
    def looks_like_python_dict(content: str) -> bool:
        """Check if content looks like Python dict syntax"""
        # Remove comments and extra whitespace
        lines = content.split('\n')
        cleaned_lines = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                cleaned_lines.append(line)
        
        cleaned_content = '\n'.join(cleaned_lines)
        
        # Check for Python dict indicators
        python_indicators = [
            "'" in cleaned_content,  # Single quotes
            "True" in cleaned_content or "False" in cleaned_content,  # Python booleans
            "None" in cleaned_content,  # Python None
        ]
        
        return any(python_indicators)
    
    @staticmethod
    def format_json(json_str: str, indent: int = 2) -> Dict[str, Any]:
        """Format JSON with proper indentation"""
        try:
            # Parse input
            parsed_data = JSONFormatter.parse_input(json_str)
            if parsed_data is None:
                return {
                    "success": False,
                    "error": "Could not parse input as JSON or Python literal",
                    "message": "Invalid format"
                }
            
            # Format with indentation
            formatted = json.dumps(parsed_data, indent=indent, ensure_ascii=False)
            return {
                "success": True,
                "formatted": formatted,
                "message": "Content formatted successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "An error occurred while formatting"
            }
    
    @staticmethod
    def minify_json(json_str: str) -> Dict[str, Any]:
        """Minify JSON by removing all whitespace"""
        try:
            # Parse input
            parsed_data = JSONFormatter.parse_input(json_str)
            if parsed_data is None:
                return {
                    "success": False,
                    "error": "Could not parse input as JSON or Python literal",
                    "message": "Invalid format"
                }
            
            # Minify by removing separators
            minified = json.dumps(parsed_data, separators=(',', ':'), ensure_ascii=False)
            return {
                "success": True,
                "minified": minified,
                "message": "Content minified successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "An error occurred while minifying"
            }
    
    @staticmethod
    def validate_json(json_str: str) -> Dict[str, Any]:
        """Validate JSON syntax"""
        try:
            # Try to parse input
            parsed_data = JSONFormatter.parse_input(json_str)
            if parsed_data is not None:
                return {
                    "success": True,
                    "message": "Content is valid and can be converted to JSON!"
                }
            else:
                return {
                    "success": False,
                    "error": "Could not parse input",
                    "message": "Content is not valid JSON or Python literal"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "An error occurred while validating"
            }
    
    @staticmethod
    def convert_to_python(json_str: str) -> Dict[str, Any]:
        """Convert JSON to Python dictionary format"""
        try:
            # Parse input
            parsed_data = JSONFormatter.parse_input(json_str)
            if parsed_data is None:
                return {
                    "success": False,
                    "error": "Could not parse input as JSON or Python literal",
                    "message": "Invalid format"
                }
            
            # Convert to Python format
            python_str = JSONFormatter.dict_to_python_str(parsed_data)
            return {
                "success": True,
                "python": python_str,
                "message": "Converted to Python format successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "An error occurred while converting"
            }
    
    @staticmethod
    def dict_to_python_str(obj: Any, indent: int = 0) -> str:
        """Convert Python object to formatted string representation"""
        if isinstance(obj, dict):
            if not obj:
                return "{}"
            items = []
            for key, value in obj.items():
                key_str = repr(key)
                value_str = JSONFormatter.dict_to_python_str(value, indent + 2)
                items.append(f"{' ' * indent}{key_str}: {value_str}")
            return "{\n" + ",\n".join(items) + "\n" + " " * (indent - 2) + "}"
        elif isinstance(obj, list):
            if not obj:
                return "[]"
            items = []
            for item in obj:
                item_str = JSONFormatter.dict_to_python_str(item, indent + 2)
                items.append(" " * indent + item_str)
            return "[\n" + ",\n".join(items) + "\n" + " " * (indent - 2) + "]"
        else:
            return repr(obj)
    
    @staticmethod
    def extract_json_from_text(text: str) -> Optional[str]:
        """Extract JSON from text that might contain other content"""
        # Try to find JSON object or array in the text
        json_patterns = [
            r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}',  # JSON object
            r'\[[^\[\]]*(?:\{[^{}]*\}[^\[\]]*)*\]'  # JSON array
        ]
        
        for pattern in json_patterns:
            matches = re.findall(pattern, text, re.DOTALL)
            for match in matches:
                try:
                    json.loads(match)
                    return match
                except:
                    continue
        
        return None

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/format', methods=['POST'])
def format_json():
    """API endpoint for formatting JSON"""
    data = request.get_json()
    json_input = data.get('json', '').strip()
    
    if not json_input:
        return jsonify({
            "success": False,
            "error": "No content provided",
            "message": "Please provide content to format"
        })
    
    result = JSONFormatter.format_json(json_input)
    return jsonify(result)

@app.route('/api/minify', methods=['POST'])
def minify_json():
    """API endpoint for minifying JSON"""
    data = request.get_json()
    json_input = data.get('json', '').strip()
    
    if not json_input:
        return jsonify({
            "success": False,
            "error": "No content provided",
            "message": "Please provide content to minify"
        })
    
    result = JSONFormatter.minify_json(json_input)
    return jsonify(result)

@app.route('/api/validate', methods=['POST'])
def validate_json():
    """API endpoint for validating JSON"""
    data = request.get_json()
    json_input = data.get('json', '').strip()
    
    if not json_input:
        return jsonify({
            "success": False,
            "error": "No content provided",
            "message": "Please provide content to validate"
        })
    
    result = JSONFormatter.validate_json(json_input)
    return jsonify(result)

@app.route('/api/convert-to-python', methods=['POST'])
def convert_to_python():
    """API endpoint for converting to Python format"""
    data = request.get_json()
    json_input = data.get('json', '').strip()
    
    if not json_input:
        return jsonify({
            "success": False,
            "error": "No content provided",
            "message": "Please provide content to convert"
        })
    
    result = JSONFormatter.convert_to_python(json_input)
    return jsonify(result)

@app.route('/api/detect-format', methods=['POST'])
def detect_format():
    """API endpoint for detecting input format"""
    data = request.get_json()
    json_input = data.get('json', '').strip()
    
    if not json_input:
        return jsonify({
            "success": False,
            "error": "No content provided",
            "message": "Please provide content to analyze"
        })
    
    result = JSONFormatter.analyze_input_format(json_input)
    return jsonify(result)

@app.route('/api/extract', methods=['POST'])
def extract_json():
    """API endpoint for extracting JSON from text"""
    data = request.get_json()
    text_input = data.get('text', '').strip()
    
    if not text_input:
        return jsonify({
            "success": False,
            "error": "No text provided",
            "message": "Please provide text to extract JSON from"
        })
    
    extracted = JSONFormatter.extract_json_from_text(text_input)
    
    if extracted:
        return jsonify({
            "success": True,
            "extracted": extracted,
            "message": "JSON extracted successfully"
        })
    else:
        return jsonify({
            "success": False,
            "error": "No valid JSON found",
            "message": "No valid JSON could be extracted from the provided text"
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 