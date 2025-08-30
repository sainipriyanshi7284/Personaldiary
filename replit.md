# Contact Book Application

## Overview

A simple Flask-based contact management system that allows users to store, view, and search personal contacts. The application uses CSV files for data persistence and provides a responsive web interface built with Bootstrap. Users can add new contacts with name, phone, and email information, view all contacts in a dashboard format, and search through their contact list.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework
- **Flask**: Chosen as the web framework for its simplicity and lightweight nature, perfect for a small-scale contact management application
- **Template Engine**: Uses Jinja2 (Flask's default) with template inheritance pattern through `base.html` for consistent UI structure

### Data Storage
- **CSV File Storage**: Uses a simple CSV file (`contacts.csv`) for data persistence instead of a database
- **Rationale**: Eliminates database setup complexity while providing human-readable storage format
- **Data Structure**: Three-column format (Name, Phone, Email) with automatic CSV initialization

### Frontend Architecture
- **Bootstrap Framework**: Uses Bootstrap with dark theme for responsive design and modern UI components
- **Font Awesome**: Integrated for consistent iconography across the interface
- **Responsive Design**: Mobile-first approach with Bootstrap's grid system

### Application Structure
- **MVC Pattern**: Clear separation between routes (controllers), templates (views), and data functions (model)
- **Modular Design**: Core application logic in `app.py` with separate entry point in `main.py`
- **Error Handling**: Comprehensive logging and exception handling for file operations

### Key Features
- **Contact Management**: Add new contacts with form validation
- **Contact Listing**: Dashboard view with contact statistics and quick actions
- **Search Functionality**: Case-insensitive partial name matching
- **Session Management**: Flask sessions with configurable secret key

## External Dependencies

### Frontend Libraries
- **Bootstrap CSS**: CDN-hosted responsive framework with dark theme variant
- **Font Awesome**: CDN-hosted icon library for UI enhancement

### Python Packages
- **Flask**: Core web framework for routing and templating
- **CSV Module**: Built-in Python module for file-based data operations
- **OS Module**: Environment variable access and file system operations
- **Logging Module**: Application logging and debugging support

### Environment Configuration
- **SESSION_SECRET**: Environment variable for Flask session security
- **Development Server**: Flask's built-in development server on port 5000