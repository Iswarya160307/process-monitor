import psutil



def list\_processes():

&#x20;   print(f"{'PID':<10}{'Name':<30}{'Status':<15}")

&#x20;   print("-" \* 55)

&#x20;   for proc in psutil.process\_iter(\['pid', 'name', 'status']):

&#x20;       try:

&#x20;           info = proc.info

&#x20;           print(f"{info\['pid']:<10}{info\['name']:<30}{info\['status']:<15}")

&#x20;       except (psutil.NoSuchProcess, psutil.AccessDenied):

&#x20;           continue



def search\_process(keyword):

&#x20;   print(f"\\nSearching for processes containing '{keyword}'...\\n")

&#x20;   found = False

&#x20;   for proc in psutil.process\_iter(\['pid', 'name']):

&#x20;       try:

&#x20;           if keyword.lower() in proc.info\['name'].lower():

&#x20;               print(f"PID: {proc.info\['pid']} | Name: {proc.info\['name']}")

&#x20;               found = True

&#x20;       except (psutil.NoSuchProcess, psutil.AccessDenied):

&#x20;           continue

&#x20;   if not found:

&#x20;       print("No matching processes found.")



if \_\_name\_\_ == "\_\_main\_\_":

&#x20;   print("Process Monitor Tool")

&#x20;   print("1. List all running processes")

&#x20;   print("2. Search for a specific process")

&#x20;   choice = input("\\nEnter choice (1 or 2): ")



&#x20;   if choice == "1":

&#x20;       list\_processes()

&#x20;   elif choice == "2":

&#x20;       keyword = input("Enter process name to search: ")

&#x20;       search\_process(keyword)

&#x20;   else:

&#x20;       print("Invalid choice!")

