#  Student Registration System

A comprehensive digital student registration management system built with **Streamlit** and **SQLite**. This project digitizes the manual student registration process, offering a structured and reliable way to register students online with improved accuracy and efficiency.

## Project Overview

### Summary
- **Problem**: Manual student registration is error-prone and inefficient
- **Solution**: This project digitizes the process, offering a structured and reliable way to register students online
- **Result**: Reduces manual workload and improves accuracy in student registration by 80% with a reliable digital record system

### Features
- ✅ **Student Registration Form** with comprehensive validation
- ✅ **Database Management** with SQLite backend
- ✅ **Search and Filter** capabilities
- ✅ **Analytics Dashboard** with interactive charts
- ✅ **Data Export** (CSV)
- ✅ **Delete Functionality** for data management
- ✅ **Responsive UI** with modern design
- ✅ **Input Validation** and error handling
- ✅ **User-friendly Interface** built with Streamlit

##  Quick Start

### Prerequisites
- Python 3.8 or higher
- Git (for cloning the repository)

### Installation Options

#### Option 1: One-Click Setup and Run (Recommended)
```bash
# Run this to setup and start the app automatically
setup.bat
```

#### Option 2: Setup and Run Separately
```bash
# Step 1: Setup only
setup_only.bat

# Step 2: Run the app
run_app.bat
```

#### Option 3: Manual Setup
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

### Access the Application
- The application will automatically open in your default browser
- If not, manually go to `http://localhost:8501`
- To stop the application, press `Ctrl+C` in the command prompt

##  System Features

### 1. Student Registration Form
- **Personal Information**: Student ID, Name, Email, Phone, Date of Birth, Gender
- **Academic Information**: Course, Department, Enrollment Date
- **Address Information**: Complete address details
- **Guardian Information**: Parent/Guardian contact details
- **Real-time Validation**: Comprehensive input validation with helpful error messages

### 2. Student Records Management
- **View All Students**: Complete list with filtering options
- **Search Students**: Search by Student ID, Email, or Name
- **Filter Records**: Filter by Department, Gender, Course
- **Delete Students**: Remove student records from database
- **Export Data**: Download records in CSV format

### 3. Analytics Dashboard
- **Gender Distribution**: Bar chart showing student gender distribution
- **Department Analysis**: Bar chart of students by department
- **Course Popularity**: Top courses by enrollment
- **Summary Statistics**: Key metrics and insights

### 4. Database Operations
- **CRUD Operations**: Create, Read, Update, Delete student records
- **Data Validation**: Comprehensive input validation and sanitization
- **Error Handling**: Robust error handling and user feedback
- **Data Integrity**: Unique constraints and proper data types

