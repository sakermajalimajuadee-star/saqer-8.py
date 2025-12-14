# إنشاء قاموس باسم student_info
student_info = {
    "Name": "Hussein",
    "University Number": 879798,
    "Specialization": "IT",
    "Academic Level": 2
}

# إضافة مفتاح جديد باسم GPA
student_info["GPA"] = "80%"

# طباعة القاموس بطريقة منسقة
print("Student Information:")
for key, value in student_info.items():
    print(f"  - {key}: {value}")