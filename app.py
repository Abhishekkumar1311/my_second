import streamlit as st
import pandas as pd
from datetime import datetime, date
import sqlite3
import os
import json

# Page configuration
st.set_page_config(
    page_title="Student Registration System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .form-container {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }
    .delete-button {
        background-color: #dc3545;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
    }
</style>
""", unsafe_allow_html=True)

# Initialize SQLite database
def init_database():
    """Initialize SQLite database"""
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    
    # Create students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            date_of_birth TEXT NOT NULL,
            gender TEXT NOT NULL,
            address TEXT,
            course TEXT NOT NULL,
            department TEXT NOT NULL,
            enrollment_date TEXT NOT NULL,
            guardian_name TEXT,
            guardian_phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def insert_student(student_data):
    """Insert a new student record"""
    try:
        conn = sqlite3.connect('students.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO students (
                student_id, first_name, last_name, email, phone,
                date_of_birth, gender, address, course, department,
                enrollment_date, guardian_name, guardian_phone
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            student_data['student_id'],
            student_data['first_name'],
            student_data['last_name'],
            student_data['email'],
            student_data['phone'],
            student_data['date_of_birth'],
            student_data['gender'],
            student_data['address'],
            student_data['course'],
            student_data['department'],
            student_data['enrollment_date'],
            student_data['guardian_name'],
            student_data['guardian_phone']
        ))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error inserting student: {e}")
        return False

def get_all_students():
    """Get all students from database"""
    try:
        conn = sqlite3.connect('students.db')
        df = pd.read_sql_query("SELECT * FROM students ORDER BY created_at DESC", conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Error retrieving students: {e}")
        return pd.DataFrame()

def search_student(search_term, search_by):
    """Search for students"""
    try:
        conn = sqlite3.connect('students.db')
        
        if search_by == 'student_id':
            query = "SELECT * FROM students WHERE student_id = ?"
        elif search_by == 'email':
            query = "SELECT * FROM students WHERE email = ?"
        elif search_by == 'name':
            query = "SELECT * FROM students WHERE first_name LIKE ? OR last_name LIKE ?"
            search_term = f"%{search_term}%"
            df = pd.read_sql_query(query, conn, params=(search_term, search_term))
        else:
            return pd.DataFrame()
        
        if search_by != 'name':
            df = pd.read_sql_query(query, conn, params=(search_term,))
        
        conn.close()
        return df
    except Exception as e:
        st.error(f"Error searching students: {e}")
        return pd.DataFrame()

def delete_student(student_id):
    """Delete a student record"""
    try:
        conn = sqlite3.connect('students.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error deleting student: {e}")
        return False

def validate_email(email):
    """Simple email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Simple phone validation"""
    import re
    phone_clean = re.sub(r'\D', '', phone)
    return len(phone_clean) >= 10

def main():
    # Initialize database
    init_database()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎓 Student Registration System</h1>
        <p>Digital Student Registration Management System</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Choose a page",
        ["📝 Register Student", "📊 View Students", "🔍 Search Student", "📈 Analytics"]
    )
    
    if page == "📝 Register Student":
        register_student_page()
    elif page == "📊 View Students":
        view_students_page()
    elif page == "🔍 Search Student":
        search_student_page()
    elif page == "📈 Analytics":
        analytics_page()

def register_student_page():
    st.header("📝 Student Registration Form")
    
    with st.container():
        st.markdown('<div class="form-container">', unsafe_allow_html=True)
        
        # Form layout in columns
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Personal Information")
            
            student_id = st.text_input("Student ID *", 
                                     placeholder="e.g., STU2024001",
                                     help="Enter a unique student ID")
            
            first_name = st.text_input("First Name *", 
                                     placeholder="Enter first name")
            
            last_name = st.text_input("Last Name *", 
                                    placeholder="Enter last name")
            
            email = st.text_input("Email Address *", 
                                placeholder="student@example.com")
            
            phone = st.text_input("Phone Number *", 
                                placeholder="(123) 456-7890")
            
            date_of_birth = st.date_input("Date of Birth *", 
                                        max_value=date.today())
            
            gender = st.selectbox("Gender *", 
                                ["Male", "Female", "Other"])
        
        with col2:
            st.subheader("Academic Information")
            
            course = st.text_input("Course *", 
                                 placeholder="e.g., Computer Science")
            
            department = st.text_input("Department *", 
                                    placeholder="e.g., Engineering")
            
            enrollment_date = st.date_input("Enrollment Date *", 
                                          max_value=date.today())
            
            st.subheader("Address Information")
            
            address = st.text_area("Address *", 
                                 placeholder="Enter complete address",
                                 height=100)
            
            st.subheader("Guardian Information")
            
            guardian_name = st.text_input("Guardian Name", 
                                        placeholder="Enter guardian's name")
            
            guardian_phone = st.text_input("Guardian Phone", 
                                         placeholder="(123) 456-7890")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Submit button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Register Student", type="primary", use_container_width=True):
                submit_registration(student_id, first_name, last_name, email, phone,
                                 date_of_birth, gender, address, course, department,
                                 enrollment_date, guardian_name, guardian_phone)

def submit_registration(student_id, first_name, last_name, email, phone,
                      date_of_birth, gender, address, course, department,
                      enrollment_date, guardian_name, guardian_phone):
    """Handle form submission and validation"""
    
    # Basic validation
    errors = []
    
    if not student_id.strip():
        errors.append("Student ID is required")
    
    if not first_name.strip():
        errors.append("First name is required")
    
    if not last_name.strip():
        errors.append("Last name is required")
    
    if not validate_email(email):
        errors.append("Please enter a valid email address")
    
    if not validate_phone(phone):
        errors.append("Please enter a valid phone number")
    
    if not address.strip():
        errors.append("Address is required")
    
    if not course.strip():
        errors.append("Course is required")
    
    if not department.strip():
        errors.append("Department is required")
    
    if errors:
        st.error("Please fix the following errors:")
        for error in errors:
            st.error(f"• {error}")
        return
    
    # Prepare student data
    student_data = {
        'student_id': student_id.strip(),
        'first_name': first_name.strip(),
        'last_name': last_name.strip(),
        'email': email.strip(),
        'phone': phone.strip(),
        'date_of_birth': date_of_birth.strftime('%Y-%m-%d'),
        'gender': gender,
        'address': address.strip(),
        'course': course.strip(),
        'department': department.strip(),
        'enrollment_date': enrollment_date.strftime('%Y-%m-%d'),
        'guardian_name': guardian_name.strip() if guardian_name else None,
        'guardian_phone': guardian_phone.strip() if guardian_phone else None
    }
    
    # Insert into database
    success = insert_student(student_data)
    
    if success:
        st.success("🎉 Student registered successfully!")
        st.balloons()
        
        # Show registration summary
        with st.expander("📋 Registration Summary", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Student ID:** {student_data['student_id']}")
                st.write(f"**Name:** {student_data['first_name']} {student_data['last_name']}")
                st.write(f"**Email:** {student_data['email']}")
                st.write(f"**Phone:** {student_data['phone']}")
            
            with col2:
                st.write(f"**Course:** {student_data['course']}")
                st.write(f"**Department:** {student_data['department']}")
                st.write(f"**Enrollment Date:** {student_data['enrollment_date']}")
                st.write(f"**Gender:** {student_data['gender']}")

def view_students_page():
    st.header("📊 Student Records")
    
    # Get all students
    students_df = get_all_students()
    
    if not students_df.empty:
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Students", len(students_df))
        
        with col2:
            male_count = len(students_df[students_df['gender'] == 'Male'])
            st.metric("Male Students", male_count)
        
        with col3:
            female_count = len(students_df[students_df['gender'] == 'Female'])
            st.metric("Female Students", female_count)
        
        with col4:
            st.metric("Departments", students_df['department'].nunique())
        
        # Filter options
        st.subheader("Filter Options")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            department_filter = st.selectbox(
                "Filter by Department",
                ["All"] + list(students_df['department'].unique())
            )
        
        with col2:
            gender_filter = st.selectbox(
                "Filter by Gender",
                ["All"] + list(students_df['gender'].unique())
            )
        
        with col3:
            course_filter = st.selectbox(
                "Filter by Course",
                ["All"] + list(students_df['course'].unique())
            )
        
        # Apply filters
        filtered_df = students_df.copy()
        
        if department_filter != "All":
            filtered_df = filtered_df[filtered_df['department'] == department_filter]
        
        if gender_filter != "All":
            filtered_df = filtered_df[filtered_df['gender'] == gender_filter]
        
        if course_filter != "All":
            filtered_df = filtered_df[filtered_df['course'] == course_filter]
        
        # Display filtered results
        st.subheader(f"Student Records ({len(filtered_df)} students)")
        
        # Select columns to display
        columns_to_show = ['student_id', 'first_name', 'last_name', 'email', 'phone', 
                          'course', 'department', 'enrollment_date', 'gender']
        
        if not filtered_df.empty:
            display_df = filtered_df[columns_to_show].rename(columns={
                'student_id': 'Student ID',
                'first_name': 'First Name',
                'last_name': 'Last Name',
                'email': 'Email',
                'phone': 'Phone',
                'course': 'Course',
                'department': 'Department',
                'enrollment_date': 'Enrollment Date',
                'gender': 'Gender'
            })
            
            st.dataframe(display_df, use_container_width=True, hide_index=True)
            
            # Delete functionality
            st.subheader("🗑️ Delete Student")
            delete_student_id = st.text_input("Enter Student ID to delete:", 
                                            placeholder="e.g., STU2024001")
            
            if st.button("🗑️ Delete Student", type="secondary"):
                if delete_student_id:
                    if delete_student(delete_student_id):
                        st.success(f"✅ Student {delete_student_id} deleted successfully!")
                        st.rerun()
                    else:
                        st.error(f"❌ Failed to delete student {delete_student_id}")
                else:
                    st.warning("Please enter a Student ID to delete")
            
            # Export to CSV
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"students_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    
    else:
        st.info("No students found in the database. Please register some students first.")

def search_student_page():
    st.header("🔍 Search Student")
    
    # Search options
    search_by = st.selectbox(
        "Search by",
        ["Student ID", "Email", "Name"]
    )
    
    search_term = st.text_input(
        f"Enter {search_by.lower()}",
        placeholder=f"Enter {search_by.lower()} to search"
    )
    
    if st.button("🔍 Search", type="primary"):
        if search_term:
            # Map search_by to database field
            search_field_map = {
                "Student ID": "student_id",
                "Email": "email",
                "Name": "name"
            }
            
            search_field = search_field_map[search_by]
            results = search_student(search_term, search_field)
            
            if not results.empty:
                st.success(f"Found {len(results)} student(s)")
                
                # Display results
                display_df = results[['student_id', 'first_name', 'last_name', 'email', 'phone', 
                                   'course', 'department', 'enrollment_date', 'gender']].rename(columns={
                    'student_id': 'Student ID',
                    'first_name': 'First Name',
                    'last_name': 'Last Name',
                    'email': 'Email',
                    'phone': 'Phone',
                    'course': 'Course',
                    'department': 'Department',
                    'enrollment_date': 'Enrollment Date',
                    'gender': 'Gender'
                })
                
                st.dataframe(display_df, use_container_width=True, hide_index=True)
                
                # Delete functionality for search results
                st.subheader("🗑️ Delete Student from Search Results")
                delete_student_id = st.text_input("Enter Student ID to delete:", 
                                                placeholder="e.g., STU2024001",
                                                key="search_delete")
                
                if st.button("🗑️ Delete Student", type="secondary", key="search_delete_btn"):
                    if delete_student_id:
                        if delete_student(delete_student_id):
                            st.success(f"✅ Student {delete_student_id} deleted successfully!")
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to delete student {delete_student_id}")
                    else:
                        st.warning("Please enter a Student ID to delete")
            else:
                st.warning("No students found matching your search criteria.")
        else:
            st.error("Please enter a search term.")

def analytics_page():
    st.header("📈 Analytics Dashboard")
    
    # Get all students data
    students_df = get_all_students()
    
    if not students_df.empty:
        # Convert date columns safely
        try:
            students_df['enrollment_date'] = pd.to_datetime(students_df['enrollment_date'])
            students_df['date_of_birth'] = pd.to_datetime(students_df['date_of_birth'])
            
            # Calculate age safely
            today = pd.Timestamp.now()
            students_df['age'] = (today - students_df['date_of_birth']).dt.days // 365
        except Exception as e:
            st.warning("Could not calculate age statistics due to date format issues")
            students_df['age'] = None
        
        # Summary statistics
        st.subheader("Summary Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Students", len(students_df))
        
        with col2:
            if students_df['age'] is not None and not students_df['age'].isna().all():
                avg_age = students_df['age'].mean()
                st.metric("Average Age", f"{avg_age:.1f} years")
            else:
                st.metric("Average Age", "N/A")
        
        with col3:
            st.metric("Total Departments", students_df['department'].nunique())
        
        with col4:
            st.metric("Total Courses", students_df['course'].nunique())
        
        # Charts using Streamlit's built-in charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Gender Distribution")
            gender_counts = students_df['gender'].value_counts()
            st.bar_chart(gender_counts)
        
        with col2:
            st.subheader("Department Distribution")
            dept_counts = students_df['department'].value_counts()
            st.bar_chart(dept_counts)
        
        # Age distribution (only if age data is available)
        if students_df['age'] is not None and not students_df['age'].isna().all():
            st.subheader("Age Distribution")
            age_data = students_df['age'].dropna()
            if not age_data.empty:
                st.histogram_chart(age_data)
            else:
                st.info("No age data available for histogram")
        else:
            st.info("Age distribution not available due to date format issues")
        
        # Course popularity
        st.subheader("Course Popularity")
        course_counts = students_df['course'].value_counts().head(10)
        st.bar_chart(course_counts)
        
        # Enrollment trends (only if date data is available)
        try:
            if not students_df['enrollment_date'].isna().all():
                st.subheader("Enrollment Trends")
                monthly_enrollments = students_df.groupby(
                    students_df['enrollment_date'].dt.to_period('M')
                ).size()
                st.line_chart(monthly_enrollments)
            else:
                st.info("Enrollment trends not available due to date format issues")
        except Exception as e:
            st.info("Enrollment trends not available due to date format issues")
    
    else:
        st.info("No data available for analytics. Please register some students first.")

if __name__ == "__main__":
    main() 