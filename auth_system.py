import hashlib

def secure_login(username, password):
    # تشفير كلمة المرور لمحاكاة الأنظمة الحقيقية
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print(f"User: {username}")
    print(f"Hashed Token: {hashed_password}")
    
    # مثال بسيط للمصادقة
    if username == "admin" and password == "salah619":
        return "Access Granted ✅"
    return "Access Denied ❌"

print(secure_login("admin", "salah619"))

