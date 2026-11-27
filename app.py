<!DOCTYPE html>
<html>
<head><title>Admin Login</title></head>
<body style="font-family: sans-serif; text-align:center; margin-top:100px;">
  <h2>Admin Login - ThomzyBlac Store</h2>
  {% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
  <form method="POST">
    <input type="password" name="password" placeholder="Enter admin password" required style="padding:10px; width:250px;">
    <br><br>
    <button type="submit" style="padding:10px 20px;">Login</button>
  </form>
</body>
</html>
