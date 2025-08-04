# Biswaroop Solution Website

A modern, responsive website for Biswaroop Solution, showcasing their technology services and products.

## Features

- Responsive design that works on all devices
- Modern and clean user interface
- Service showcase section
- Contact form
- About us section
- Python backend for serving the website and handling images

## Technologies Used

- HTML5
- CSS3
- Font Awesome for icons
- SVG graphics for logo and service images
- Python for backend server
- Flask web framework
- Pillow for image processing

## Pages

- Home page with hero section
- Services section showcasing different offerings
- About Us section with company information
- Contact section with form and contact details

## How to Use

### Option 1: Run with Flask Server (Recommended)

1. Make sure Python 3.7 or higher is installed on your system
2. Double-click on `run_server.bat` to:
   - Create a virtual environment
   - Install required dependencies
   - Process images with Pillow
   - Start the Flask server
3. Open your browser and navigate to `http://localhost:5000`

### Option 2: Run with Simple Python Server

If you encounter issues with the Flask server or dependencies:

1. Make sure Python 3.7 or higher is installed on your system
2. Double-click on `run_simple_server.bat` to:
   - Install Pillow if needed
   - Process images with Pillow
   - Start a simple HTTP server
3. Open your browser and navigate to `http://localhost:8000`

### Option 3: Open HTML File Directly

For quick viewing without a server:

1. Simply open the `index.html` file in your web browser

## Requirements

For the Python backend:

```
flask==2.0.1
Pillow==8.3.1
Werkzeug==2.0.1
Jinja2==3.0.1
MarkupSafe==2.0.1
itsdangerous==2.0.1
click==8.0.1
colorama==0.4.4
```

## Image Processing

The website uses Pillow (Python Imaging Library) to:
- Process SVG content in PNG files
- Create placeholder images if needed
- Ensure all service images are properly displayed

## Services Offered

- Computer Services
- CCTV Camera
- Flex Printing
- Fiber Optic

## Contact

For more information, contact Biswaroop Solution at:
- Phone: 9938410706, 7854997691
- Email: info@biswaroopsolution.com

## License

This project is licensed under the MIT License.