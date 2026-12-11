from flask import Flask, jsonify, request

app = Flask(__name__)

# Dummy database (Sirf local testing ke liye)
USERS = {
    "user_free": {"subscribed": False},
    "user_pro": {"subscribed": True}
}

PREMIUM_DATA = "Yeh secret content sirf active subscribers ke liye hai!"

@app.route("/get-content")
def get_content():
    # URL query se user ka naam lena (Real apps mein yahan secure Session/JWT hota hai)
    username = request.args.get("user")
    
    user = USERS.get(username)
    
    # 1. Check karein ki user exist karta hai ya nahi
    if not user:
        return jsonify({"error": "Unauthorized: Pehle login karein"}), 401
        
    # 2. Server-side par subscription status verify karein
    if not user["subscribed"]:
        return jsonify({"error": "Forbidden: Yeh content dekhne ke liye subscription zaroori hai"}), 403
        
    # 3. Agar sab sahi hai, tabhi data bhejein
    return jsonify({"status": "Success", "data": PREMIUM_DATA}), 200

if __name__ == "__main__":
    app.run(debug=True)