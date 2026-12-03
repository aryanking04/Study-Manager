sessions = [] # This list stores all study sessions
def add_session(subject, duration):
    session = {"subject": subject, "duration": duration}
    sessions.append(session)
    print(f"Session added successfully: {subject} - {duration} minutes.")

def view_sessions():
    if not sessions:
        print("No study sessions recorded.")
        return
    print("\n --- All Study Sessions ---")
    for number, session in enumerate(sessions, start=1):
        print(f"{number}. Subject: {session['subject']}, Duration: {session['duration']} minutes")

def total_study_time():
    total_time = 0
    for session in sessions:
        total_time += session['duration']
    print(f"\nTotal study time: {total_time} minutes.")          

def subject_wise_time():
    if not sessions:
        print("No study sessions recorded.")
        return
    subject_time = {}
    for session in sessions:
        subject = session['subject']
        duration = session['duration']
        if subject in subject_time:
            subject_time[subject] += duration
        else:
            subject_time[subject] = duration
    print("\n --- Subject-wise Study Time ---")
    for subject, time in subject_time.items():
        print(f"Subject: {subject}, Total Duration: {time} minutes") 

def main():
    while True:
        print("\n --- Study Session Manager ---")
        print("1. Add a study session")
        print("2. View all study sessions")
        print("3. View total study time")
        print("4. View subject-wise study time")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            subject = input("Enter the subject: ")
            duration = int(input("Enter the duration in minutes: "))
            add_session(subject, duration)
        elif choice == '2':
            view_sessions()
        elif choice == '3':
            total_study_time()
        elif choice == '4':
            subject_wise_time()
        elif choice == '5':
            print("Exiting the Study Session Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")      

if __name__ == "__main__":
    main()
