import psutil

def list_processes():
    print(f"{'PID':<10}{'Name':<30}{'Status':<15}")
    print("-" * 55)
    for proc in psutil.process_iter(['pid', 'name', 'status']):
        try:
            info = proc.info
            print(f"{info['pid']:<10}{info['name']:<30}{info['status']:<15}")
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

def search_process(keyword):
    print(f"\nSearching for processes containing '{keyword}'...\n")
    found = False
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if keyword.lower() in proc.info['name'].lower():
                print(f"PID: {proc.info['pid']} | Name: {proc.info['name']}")
                found = True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    if not found:
        print("No matching processes found.")

if __name__ == "__main__":
    print("Process Monitor Tool")
    print("1. List all running processes")
    print("2. Search for a specific process")
    choice = input("\nEnter choice (1 or 2): ")

    if choice == "1":
        list_processes()
    elif choice == "2":
        keyword = input("Enter process name to search: ")
        search_process(keyword)
    else:
        print("Invalid choice!")