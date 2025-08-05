import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import json
import re
import ast
from typing import Optional, Union, Dict, Any
import os
import sys

class LineNumberedText(tk.Frame):
    """Custom text widget with line numbers"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent)
        
        # Create text widget
        self.text = tk.Text(self, **kwargs)
        self.text.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Create line numbers widget
        self.line_numbers = tk.Text(self, width=4, padx=2, takefocus=0,
                                   border=0, background='#f0f0f0',
                                   state='disabled', font=("Consolas", 10))
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        
        # Bind events
        self.text.bind('<Key>', self.on_key)
        self.text.bind('<MouseWheel>', self.on_scroll)
        self.text.bind('<Button-1>', self.on_click)
        self.text.bind('<KeyRelease>', self.on_key_release)
        
        # Update line numbers
        self.update_line_numbers()
        
    def on_key(self, event):
        """Handle key events"""
        self.after(10, self.update_line_numbers)
        
    def on_scroll(self, event):
        """Handle scroll events"""
        self.line_numbers.yview_moveto(self.text.yview()[0])
        
    def on_click(self, event):
        """Handle click events"""
        self.line_numbers.yview_moveto(self.text.yview()[0])
        
    def on_key_release(self, event):
        """Handle key release events"""
        self.update_line_numbers()
        
    def update_line_numbers(self):
        """Update the line numbers display"""
        self.line_numbers.config(state='normal')
        self.line_numbers.delete(1.0, tk.END)
        
        # Get the number of lines
        lines = self.text.get(1.0, tk.END).split('\n')
        line_count = len(lines)
        
        # Add line numbers
        for i in range(1, line_count + 1):
            self.line_numbers.insert(tk.END, f"{i}\n")
            
        self.line_numbers.config(state='disabled')
        
        # Sync scroll position
        self.line_numbers.yview_moveto(self.text.yview()[0])
        
    def get(self, start, end=None):
        """Get text content"""
        return self.text.get(start, end)
        
    def insert(self, index, chars):
        """Insert text"""
        self.text.insert(index, chars)
        self.update_line_numbers()
        
    def delete(self, start, end=None):
        """Delete text"""
        self.text.delete(start, end)
        self.update_line_numbers()
        
    def config(self, **kwargs):
        """Configure text widget"""
        return self.text.config(**kwargs)

class JSONFormatterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("JSON Formatter & Beautifier")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # State variables
        self.is_fullscreen_output = False
        self.output_format = "json"  # "json" or "python"
        
        # Create page container
        self.page_container = ttk.Frame(root)
        self.page_container.pack(fill=tk.BOTH, expand=True)
        
        # Create pages
        self.normal_page = ttk.Frame(self.page_container)
        self.fullscreen_page = ttk.Frame(self.page_container)
        
        # Initialize pages
        self.create_normal_page()
        self.create_fullscreen_page()
        
        # Show normal page by default
        self.show_normal_page()
        
        # Setup bindings
        self.setup_bindings()
        
    def create_normal_page(self):
        """Create the normal layout page"""
        # Configure grid weights for normal page
        self.normal_page.columnconfigure(0, weight=1)
        self.normal_page.rowconfigure(1, weight=1)
        self.normal_page.rowconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(self.normal_page, 
                               text="JSON Formatter & Beautifier",
                               font=("Segoe UI", 16, "bold"))
        title_label.grid(row=0, column=0, pady=(5, 10))
        
        # Input section
        input_frame = ttk.LabelFrame(self.normal_page, text="Input JSON or Python Dict", padding="5")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5), padx=5)
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)
        
        # Input text area with line numbers
        self.input_text = LineNumberedText(
            input_frame,
            wrap=tk.NONE,
            width=80,
            height=15,
            font=("Consolas", 10)
        )
        self.input_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
        # Input buttons frame
        input_buttons_frame = ttk.Frame(input_frame)
        input_buttons_frame.grid(row=0, column=1, sticky=(tk.N, tk.S))
        input_buttons_frame.rowconfigure(0, weight=1)
        
        # Clear input button
        self.clear_input_btn = ttk.Button(
            input_buttons_frame,
            text="Clear Input",
            command=self.clear_input
        )
        self.clear_input_btn.grid(row=0, column=0, pady=(0, 5))
        
        # Load from file button
        self.load_file_btn = ttk.Button(
            input_buttons_frame,
            text="Load File",
            command=self.load_from_file
        )
        self.load_file_btn.grid(row=1, column=0, pady=(0, 5))
        
        # Detect format button
        self.detect_btn = ttk.Button(
            input_buttons_frame,
            text="Detect Format",
            command=self.detect_format
        )
        self.detect_btn.grid(row=2, column=0, pady=(0, 5))
        
        # Action buttons frame
        action_frame = ttk.Frame(self.normal_page)
        action_frame.grid(row=2, column=0, pady=5, padx=5)
        
        # Format button
        self.format_btn = ttk.Button(
            action_frame,
            text="Format JSON",
            command=self.format_json
        )
        self.format_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Minify button
        self.minify_btn = ttk.Button(
            action_frame,
            text="Minify JSON",
            command=self.minify_json
        )
        self.minify_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Validate button
        self.validate_btn = ttk.Button(
            action_frame,
            text="Validate JSON",
            command=self.validate_json
        )
        self.validate_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Convert to Python button
        self.to_python_btn = ttk.Button(
            action_frame,
            text="To Python Dict",
            command=self.convert_to_python
        )
        self.to_python_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Copy button
        self.copy_btn = ttk.Button(
            action_frame,
            text="Copy Output",
            command=self.copy_output
        )
        self.copy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Save button
        self.save_btn = ttk.Button(
            action_frame,
            text="Save Output",
            command=self.save_output
        )
        self.save_btn.pack(side=tk.LEFT)
        
        # Output section
        self.output_frame = ttk.LabelFrame(self.normal_page, text="Formatted Output", padding="5")
        self.output_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=(0, 5))
        self.output_frame.columnconfigure(0, weight=1)
        self.output_frame.rowconfigure(1, weight=1)
        
        # Output controls frame
        output_controls_frame = ttk.Frame(self.output_frame)
        output_controls_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        output_controls_frame.columnconfigure(1, weight=1)
        
        # Output format toggle
        self.format_var = tk.StringVar(value="json")
        format_label = ttk.Label(output_controls_frame, text="Output Format:")
        format_label.grid(row=0, column=0, padx=(0, 5))
        
        self.json_radio = ttk.Radiobutton(
            output_controls_frame,
            text="JSON",
            variable=self.format_var,
            value="json",
            command=self.toggle_output_format
        )
        self.json_radio.grid(row=0, column=1, padx=(0, 10))
        
        self.python_radio = ttk.Radiobutton(
            output_controls_frame,
            text="Python Object",
            variable=self.format_var,
            value="python",
            command=self.toggle_output_format
        )
        self.python_radio.grid(row=0, column=2, padx=(0, 10))
        
        # Full screen button
        self.fullscreen_btn = ttk.Button(
            output_controls_frame,
            text="Full Screen",
            command=self.toggle_fullscreen_output
        )
        self.fullscreen_btn.grid(row=0, column=3)
        
        # Output text area with line numbers
        self.output_text = LineNumberedText(
            self.output_frame,
            wrap=tk.NONE,
            width=80,
            height=15,
            font=("Consolas", 10)
        )
        self.output_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=0, pady=0)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = ttk.Label(
            self.normal_page,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_bar.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 5), padx=5)
        
    def create_fullscreen_page(self):
        """Create the fullscreen layout page"""
        # Configure the fullscreen page to use all available space
        self.fullscreen_page.columnconfigure(0, weight=1)
        self.fullscreen_page.rowconfigure(1, weight=1)
        
        # Minimal header with just essential controls
        header_frame = ttk.Frame(self.fullscreen_page)
        header_frame.pack(fill=tk.X, padx=3, pady=1)
        
        # Exit fullscreen button (left side)
        self.exit_fullscreen_btn = ttk.Button(
            header_frame,
            text="Exit Full Screen (ESC)",
            command=self.exit_fullscreen_output
        )
        self.exit_fullscreen_btn.pack(side=tk.LEFT)
        
        # Output format controls (right side)
        format_frame = ttk.Frame(header_frame)
        format_frame.pack(side=tk.RIGHT)
        
        format_label = ttk.Label(format_frame, text="Format:")
        format_label.pack(side=tk.LEFT, padx=(0, 3))
        
        self.fullscreen_json_radio = ttk.Radiobutton(
            format_frame,
            text="JSON",
            variable=self.format_var,
            value="json",
            command=self.toggle_output_format
        )
        self.fullscreen_json_radio.pack(side=tk.LEFT, padx=(0, 5))
        
        self.fullscreen_python_radio = ttk.Radiobutton(
            format_frame,
            text="Python",
            variable=self.format_var,
            value="python",
            command=self.toggle_output_format
        )
        self.fullscreen_python_radio.pack(side=tk.LEFT)
        
        # Fullscreen output text area with line numbers (takes up remaining space)
        self.fullscreen_output_text = LineNumberedText(
            self.fullscreen_page,
            wrap=tk.NONE,
            font=("Consolas", 10),
            relief=tk.FLAT,
            borderwidth=0
        )
        self.fullscreen_output_text.pack(fill=tk.BOTH, expand=True, padx=3, pady=(1, 3))
        
    def show_normal_page(self):
        """Show the normal page and hide fullscreen page"""
        self.fullscreen_page.pack_forget()
        self.normal_page.pack(fill=tk.BOTH, expand=True)
        self.is_fullscreen_output = False
        
    def show_fullscreen_page(self):
        """Show the fullscreen page and hide normal page"""
        self.normal_page.pack_forget()
        self.fullscreen_page.pack(fill=tk.BOTH, expand=True)
        self.is_fullscreen_output = True
        
        # Sync output content
        if hasattr(self, 'output_text'):
            content = self.output_text.get(1.0, tk.END)
            self.fullscreen_output_text.delete(1.0, tk.END)
            self.fullscreen_output_text.insert(1.0, content)
        
    def setup_bindings(self):
        """Setup keyboard shortcuts and bindings"""
        self.root.bind('<Control-f>', lambda e: self.format_json())
        self.root.bind('<Control-m>', lambda e: self.minify_json())
        self.root.bind('<Control-v>', lambda e: self.validate_json())
        self.root.bind('<Control-p>', lambda e: self.convert_to_python())
        self.root.bind('<Control-c>', lambda e: self.copy_output())
        self.root.bind('<Control-s>', lambda e: self.save_output())
        self.root.bind('<Control-l>', lambda e: self.load_from_file())
        self.root.bind('<Control-d>', lambda e: self.detect_format())
        self.root.bind('<F11>', lambda e: self.toggle_fullscreen_output())
        self.root.bind('<Escape>', lambda e: self.exit_fullscreen_output())
        
        # Auto-format on paste
        self.input_text.text.bind('<Control-v>', self.on_paste)
        
    def on_paste(self, event):
        """Handle paste events with auto-formatting"""
        self.root.after(100, self.auto_format_on_paste)
        return None
        
    def auto_format_on_paste(self):
        """Auto-format JSON when pasted"""
        try:
            content = self.input_text.get(1.0, tk.END).strip()
            if content and self.is_valid_input(content):
                self.format_json()
        except:
            pass
            
    def toggle_output_format(self):
        """Toggle between JSON and Python output format"""
        self.output_format = self.format_var.get()
        # Re-format current content if any
        if hasattr(self, 'current_parsed_data') and self.current_parsed_data is not None:
            self.update_output_display()
            
    def toggle_fullscreen_output(self):
        """Toggle fullscreen mode for output section"""
        if not self.is_fullscreen_output:
            self.enter_fullscreen_output()
        else:
            self.exit_fullscreen_output()
            
    def enter_fullscreen_output(self):
        """Enter fullscreen mode for output section"""
        if self.is_fullscreen_output:
            return
            
        # Sync output content before switching
        if hasattr(self, 'output_text'):
            content = self.output_text.get(1.0, tk.END)
            self.fullscreen_output_text.delete(1.0, tk.END)
            self.fullscreen_output_text.insert(1.0, content)
        
        # Switch to fullscreen page
        self.show_fullscreen_page()
        
    def exit_fullscreen_output(self):
        """Exit fullscreen mode"""
        if not self.is_fullscreen_output:
            return
            
        # Sync output content back to normal page
        if hasattr(self, 'fullscreen_output_text'):
            content = self.fullscreen_output_text.get(1.0, tk.END)
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, content)
        
        # Switch back to normal page
        self.show_normal_page()
        self.status_var.set("Ready")
        
    def update_output_display(self):
        """Update the output display based on current format"""
        if not hasattr(self, 'current_parsed_data') or self.current_parsed_data is None:
            return
            
        try:
            if self.output_format == "json":
                formatted_content = json.dumps(self.current_parsed_data, indent=2, ensure_ascii=False)
            else:  # python
                formatted_content = self.dict_to_python_str(self.current_parsed_data)
                
            # Update the appropriate output text widget
            if self.is_fullscreen_output:
                self.fullscreen_output_text.delete(1.0, tk.END)
                self.fullscreen_output_text.insert(1.0, formatted_content)
            else:
                self.output_text.delete(1.0, tk.END)
                self.output_text.insert(1.0, formatted_content)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update output: {str(e)}")
            
    def clear_input(self):
        """Clear the input text area"""
        self.input_text.delete(1.0, tk.END)
        self.status_var.set("Input cleared")
        
    def load_from_file(self):
        """Load JSON from a file"""
        file_path = filedialog.askopenfilename(
            title="Select JSON file",
            filetypes=[("JSON files", "*.json"), ("Python files", "*.py"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.input_text.delete(1.0, tk.END)
                    self.input_text.insert(1.0, content)
                    self.status_var.set(f"Loaded: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
                
    def detect_format(self):
        """Detect the format of the input and display information"""
        try:
            input_content = self.input_text.get(1.0, tk.END).strip()
            if not input_content:
                messagebox.showwarning("Warning", "Please enter some content to detect")
                return
                
            format_info = self.analyze_input_format(input_content)
            messagebox.showinfo("Format Detection", format_info)
            self.status_var.set("Format detected")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_var.set("Error occurred")
            
    def analyze_input_format(self, content: str) -> str:
        """Analyze the format of the input content"""
        # Try to parse as JSON
        try:
            json.loads(content)
            return "✅ Valid JSON string detected"
        except:
            pass
            
        # Try to parse as Python literal
        try:
            ast.literal_eval(content)
            return "🐍 Valid Python literal (dict/list) detected"
        except:
            pass
            
        # Check if it looks like Python dict syntax
        if self.looks_like_python_dict(content):
            return "🐍 Python dict syntax detected (may need conversion)"
            
        return "❓ Unknown format - could not parse as JSON or Python literal"
        
    def looks_like_python_dict(self, content: str) -> bool:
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
        
    def parse_input(self, content: str) -> Union[Dict, list, None]:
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
        
    def is_valid_input(self, text: str) -> bool:
        """Check if text is valid JSON or Python literal"""
        return self.parse_input(text) is not None
        
    def format_json(self):
        """Format and beautify JSON"""
        try:
            input_content = self.input_text.get(1.0, tk.END).strip()
            if not input_content:
                messagebox.showwarning("Warning", "Please enter some content to format")
                return
                
            # Parse input
            parsed_data = self.parse_input(input_content)
            if parsed_data is None:
                messagebox.showerror("Error", "Could not parse input as JSON or Python literal")
                return
                
            # Store parsed data for format switching
            self.current_parsed_data = parsed_data
            
            # Update output
            self.update_output_display()
            
            self.status_var.set("Content formatted successfully")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_var.set("Formatting failed")
            
    def minify_json(self):
        """Minify JSON (remove all whitespace)"""
        try:
            input_content = self.input_text.get(1.0, tk.END).strip()
            if not input_content:
                messagebox.showwarning("Warning", "Please enter some content to minify")
                return
                
            # Parse input
            parsed_data = self.parse_input(input_content)
            if parsed_data is None:
                messagebox.showerror("Error", "Could not parse input as JSON or Python literal")
                return
                
            # Store parsed data
            self.current_parsed_data = parsed_data
            
            # Minify JSON
            minified_json = json.dumps(parsed_data, separators=(',', ':'), ensure_ascii=False)
            
            # Update output
            if self.is_fullscreen_output:
                self.fullscreen_output_text.delete(1.0, tk.END)
                self.fullscreen_output_text.insert(1.0, minified_json)
            else:
                self.output_text.delete(1.0, tk.END)
                self.output_text.insert(1.0, minified_json)
            
            self.status_var.set("Content minified successfully")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_var.set("Minification failed")
            
    def validate_json(self):
        """Validate JSON syntax"""
        try:
            input_content = self.input_text.get(1.0, tk.END).strip()
            if not input_content:
                messagebox.showwarning("Warning", "Please enter some content to validate")
                return
                
            # Try to parse input
            parsed_data = self.parse_input(input_content)
            if parsed_data is not None:
                messagebox.showinfo("Success", "Content is valid and can be converted to JSON!")
                self.status_var.set("Validation successful")
            else:
                messagebox.showerror("Error", "Content is not valid JSON or Python literal")
                self.status_var.set("Validation failed")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_var.set("Validation failed")
            
    def convert_to_python(self):
        """Convert JSON to Python dictionary format"""
        try:
            input_content = self.input_text.get(1.0, tk.END).strip()
            if not input_content:
                messagebox.showwarning("Warning", "Please enter some content to convert")
                return
                
            # Parse input
            parsed_data = self.parse_input(input_content)
            if parsed_data is None:
                messagebox.showerror("Error", "Could not parse input as JSON or Python literal")
                return
                
            # Store parsed data
            self.current_parsed_data = parsed_data
            
            # Convert to Python format
            python_str = self.dict_to_python_str(parsed_data)
            
            # Update output
            if self.is_fullscreen_output:
                self.fullscreen_output_text.delete(1.0, tk.END)
                self.fullscreen_output_text.insert(1.0, python_str)
            else:
                self.output_text.delete(1.0, tk.END)
                self.output_text.insert(1.0, python_str)
            
            self.status_var.set("Converted to Python format")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_var.set("Conversion failed")
            
    def dict_to_python_str(self, obj: Any, indent: int = 0) -> str:
        """Convert Python object to formatted string representation"""
        if isinstance(obj, dict):
            if not obj:
                return "{}"
            items = []
            for key, value in obj.items():
                key_str = repr(key)
                value_str = self.dict_to_python_str(value, indent + 2)
                items.append(f"{' ' * indent}{key_str}: {value_str}")
            return "{\n" + ",\n".join(items) + "\n" + " " * (indent - 2) + "}"
        elif isinstance(obj, list):
            if not obj:
                return "[]"
            items = []
            for item in obj:
                item_str = self.dict_to_python_str(item, indent + 2)
                items.append(" " * indent + item_str)
            return "[\n" + ",\n".join(items) + "\n" + " " * (indent - 2) + "]"
        else:
            return repr(obj)
            
    def copy_output(self):
        """Copy output to clipboard"""
        try:
            if self.is_fullscreen_output:
                output_content = self.fullscreen_output_text.get(1.0, tk.END).strip()
            else:
                output_content = self.output_text.get(1.0, tk.END).strip()
                
            if not output_content:
                messagebox.showwarning("Warning", "No output to copy")
                return
                
            self.root.clipboard_clear()
            self.root.clipboard_append(output_content)
            self.status_var.set("Output copied to clipboard")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")
            self.status_var.set("Copy failed")
            
    def save_output(self):
        """Save output to file"""
        if self.is_fullscreen_output:
            output_content = self.fullscreen_output_text.get(1.0, tk.END).strip()
        else:
            output_content = self.output_text.get(1.0, tk.END).strip()
            
        if not output_content:
            messagebox.showwarning("Warning", "No output to save")
            return
            
        # Determine default extension based on format
        if self.output_format == "python":
            default_ext = ".py"
            file_types = [("Python files", "*.py"), ("All files", "*.*")]
        else:
            default_ext = ".json"
            file_types = [("JSON files", "*.json"), ("All files", "*.*")]
            
        file_path = filedialog.asksaveasfilename(
            title="Save file",
            defaultextension=default_ext,
            filetypes=file_types
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(output_content)
                self.status_var.set(f"Saved: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = JSONFormatterApp(root)
    
    # Center the window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main() 