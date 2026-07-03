import sys

def show_main_menu(data):
    while True:
        total_classes = len(data)
        print("1. Record Attendance")
        print("2. View Attendance Summary")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")
        if choice == '1':
            record_attendance(data)
        elif choice == '2':
            view_attendance_summary(data)
        elif choice == '3':
            exit_program(total_classes)
        else:
            print("Invalid choice. Please try again.")

def exit_program(total_records):
    print(f"\nExiting... Total attendance records captured: {total_records}")
    print("Goodbye!")
    sys.exit(0)

def get_class_information():
    class_name = input("Enter the class name: ")
    subject_name = input("Enter the subject name: ")
    total_students =int(input("Enter Total Students: "))
    return class_name, subject_name, total_students

def record_attendance(data):
    class_name, subject_name, total_students = get_class_information()
    attendance = {}
    for i in range(total_students):
        while True:
            student_name = input(f"Student name {i + 1}: ")
            status = input(f"Is {student_name} present? (P/A): ").upper()
            if status == 'P':
                attendance[student_name] = 'Present'
                break
            elif status == 'A':
                attendance[student_name] = 'Absent'
                break
            else:
                print("Invalid Attendance Status. Please Enter again.")
    key = class_name + " - " + subject_name
    data[key] = attendance
    save_attendance(class_name, subject_name, attendance)
    while True:
        back_to_menu = input("Would you like to go back to the main menu? (Y/N): ").upper()
        if back_to_menu == 'Y':
            return True 
        elif back_to_menu == 'N':
            exit_program(len(data))
        else:
            print("Invalid input. Please enter 'Y' for Yes or 'N' for No.")

def calculate_attendance(attendance):
    total_students = len(attendance)
    present_count = sum(1 for status in attendance.values() if status == 'Present')
    absent_count = total_students - present_count
    attendance_percentage = (present_count / total_students) * 100 if total_students > 0 else 0
    attendance_status = "Excellent" if attendance_percentage >= 90 else "Good" if attendance_percentage >= 75 and attendance_percentage <= 89 else "Poor"
    return present_count, absent_count, attendance_percentage, attendance_status

def save_attendance(class_name, subject_name, attendance):
    print(f"\nAttendance saved for {class_name} - {subject_name}")
    print()

def display_report(class_name, subject_name, attendance):
    present_count, absent_count, attendance_percentage, attendance_status = calculate_attendance(attendance)
    print("===========================================================================")
    print("********************* CLASSROOM ATTENDANCE REPORT *********************")
    print("===========================================================================")
    
    print(f"Class name        : {class_name}")
    print(f"Subject name      : {subject_name}")
    print(f"Total Students    : {len(attendance)}")
    print(f"Present Students  : {present_count}")
    print(f"Absent Students   : {absent_count}")
    print(f"Present Percentage: {attendance_percentage:.2f}%")
    print(f"Status            : {attendance_status}")
    print(f"Present : {'*' * present_count}")
    print(f"Absent  : {'*' * absent_count}")
    print("===========================================================================")
        
def view_attendance_summary(data):
    print("Classes Processed: ", len(data))
    class_name = input("Enter the class name: ")
    subject_name = input("Enter the subject name: ")
    key = class_name + " - " + subject_name
    if key in data:
        display_report(class_name, subject_name, data[key])
    else:
        print("No attendance records found for this class/subject.")



def main():
    print("===========================================================================")
    print("*************CLASSROOM ATTENDANCE ANALYTICS SYSTEM*************")
    print("===========================================================================")
    attendance_data = {}
    show_main_menu(attendance_data)


if __name__ == "__main__":
    main()