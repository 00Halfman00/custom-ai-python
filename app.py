from flask import Flask, render_template, request, jsonify
from google.adk.runners import InMemoryRunner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import logging
import os
import character

app = Flask(__name__)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Persistent session service to keep conversation history
session_service = InMemorySessionService()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
async def chat():
    # Get data from request
    data = request.get_json()
    if not data:
        return jsonify({"response": "*Static hiss* No input data detected!"}), 400

    # Handle the key names from your script.js
    user_text = data.get("text")
    session_id = data.get("sessionId", "default_session")

    if not user_text:
        return jsonify({"response": "Input field is empty!"}), 400

    try:
        # 1. Create a FRESH agent and runner for THIS request
        # This ensures the model client is bound to the CURRENT event loop
        # avoiding "RuntimeError: Event loop is closed"
        agent = character.create_agent()
        runner = InMemoryRunner(
            agent=agent,
            app_name="companion_ai"
        )
        # Manually inject our persistent session service
        runner.session_service = session_service

        # 2. Retrieve or create session dynamically
        adk_session = await runner.session_service.get_session(
            app_name=runner.app_name, user_id="inapp_user", session_id=session_id
        )
        if adk_session is None:
            adk_session = await runner.session_service.create_session(
                app_name=runner.app_name, user_id="inapp_user", session_id=session_id
            )

        # 3. Wrap the message in the Content/Part structure
        content = types.Content(role="user", parts=[types.Part(text=user_text)])
        
        response_text = ""
        # 4. Run the runner using the session's internal IDs
        async for event in runner.run_async(
            user_id=adk_session.user_id,
            session_id=adk_session.id,
            new_message=content,
        ):
            if event.content and event.content.parts and event.content.parts[0].text:
                response_text += event.content.parts[0].text

        return jsonify({"response": response_text})

    except Exception as e:
        logger.error(f"Error during runner.run_async: {e}")
        return jsonify({"response": f"*Bleep!* System error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
