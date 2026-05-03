from User import User
from utils import assign_usage_track, print_users, export_to_excel

# Raw Data (corrected key)
users_data = [
    {"id": 1, "name": "Anand", "internet_usage_in_gb": {"q1": 25, "q2": 5, "q3": 50, "q4": 5}},
    {"id": 2, "name": "Bob", "internet_usage_in_gb": {"q1": 250, "q2": 5, "q3": 570, "q4": 5}},
    {"id": 3, "name": "Cedric", "internet_usage_in_gb": {"q1": 25, "q2": 60, "q3": 50, "q4": 567}},
    {"id": 4, "name": "Devi", "internet_usage_in_gb": {"q1": 253, "q2": 35, "q3": 507, "q4": 65}},
]

users = []

# Convert dict → object
for data in users_data:
    user = User(data["id"], data["name"], data["internet_usage_in_gb"])

    # Assign usage track using utils
    track = assign_usage_track(user.total_usage)
    user.set_usage_track(track)

    users.append(user)

# Output to terminal
print_users(users)

# Export to Excel
export_to_excel(users)

print("\nExcel file created successfully!")