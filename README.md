# WebPico

A lightweight MicroPython web framework for Raspberry Pi Pico W, inspired by Django. WebPico makes it easy to build web-controlled IoT projects with routing, templating, and no external dependencies.

## Features

- **Django-style Routing**: Clean, decorator-based route registration
- **HTML Templating**: Built-in template system for dynamic pages
- **HTTP/1.0 Server**: Custom request handler
- **Zero Dependencies**: Requires only MicroPython standard libraries
- **Extensible**: Easy-to-extend framework for custom routing logic
- **IoT Ready**: Control hardware directly from web interfaces

## Quick Start

### Prerequisites
- Raspberry Pi Pico W
- WiFi credentials

### Installation

1. **Clone the repository**
```bash
   git clone https://github.com/22or/WebPico.git
```

2. **Copy files to your Pico W**
   - Transfer all files to the Pico's root directory
   - Use Thonny, rshell, or ampy

3. **Configure WiFi**
   - Edit `main.py` with your WiFi credentials
   - Save and reset the Pico

4. **Done.** The server starts automatically when the Pico powers on

## Usage

### LED Control Example

The included example demonstrates controlling the Pico's onboard LED via web interface:

- **`GET /`** - Home page
- **`POST /led`** - Set LED based on form data

Visit `http://<pico-ip-address>` in your browser to control the LED.

## Project Structure
```
WebPico/
├── webserver.py        # Core framework
├── main.py             # Entry point, WiFi setup, and route definitions
└── led_control/        # Controller and HTML template for example LED app
    ├── led_control.py
    └── led_control.html
```

## Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
