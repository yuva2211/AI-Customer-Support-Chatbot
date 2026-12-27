
from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import get_all_orders, save_chat, get_chat_history

app = Flask(__name__)


# Customer chatbot page
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot response
@app.route("/get_response", methods=["POST"])
def reply():

    user_message = request.json["message"]

    bot_response = get_response(user_message)

    # Save chat in database
    save_chat(user_message, bot_response)

    return jsonify({"response": bot_response})


# Admin dashboard
@app.route("/admin")
def admin():

    orders = get_all_orders()

    return render_template("admin.html", orders=orders)


# Chat history page
@app.route("/history")
def history():

    chats = get_chat_history()

    return render_template("history.html", chats=chats)


if __name__ == "__main__":
    app.run(debug=True)
