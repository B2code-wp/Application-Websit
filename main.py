from flask import Flask, request, jsonify
p

import smtplib

app = Flask(__name__)

@app.route('/sendApplication', methods=['POST'])
def send_application():
    data = request.json
    name = data['name']
    email = data['email']
    details = data['details']
    
    # Email logic
    
    try:
        with smtplib.SMTP("smtp.example.com", 587) as server:
            server.starttls()
            server.login("your_email@example.com", "password")
            message = f"Name: {name}\nEmail: {email}\nDetails: {details}"
            server.sendmail("your_email@example.com", email, message)
        return jsonify({"status": "success"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)