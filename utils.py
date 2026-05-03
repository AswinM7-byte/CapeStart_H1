from openpyxl import Workbook


def assign_usage_track(total):
    if 52 <= total <= 10000000:
        return "Heavy Usage"
    elif 26 <= total <= 50:
        return "Medium Usage"
    elif 11 <= total <= 25:
        return "Low Usage"
    elif 0 <= total <= 10:
        return "Minimal"
    else:
        return "Unknown"


def print_users(users):
    for user in users:
        print(f"User Name: {user.name}")
        print(f"Usage Track: {user.usage_track}")
        print("-" * 30)


def export_to_excel(users, filename="internet_usage.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Internet Usage"

    # Header
    ws.append(["Id", "Name", "Total Internet Usage (GB)", "Usage Track"])

    # Data
    for user in users:
        ws.append([user.id, user.name, user.total_usage, user.usage_track])

    wb.save(filename)