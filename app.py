from flask import Flask, render_template, request
import requests
import json

app = Flask(__name__)


API_KEY = "YOUR_API_KEY_HERE" 

def ai_study_helper(action, topic):
    if action == "explain":
        prompt = f"Explain the concept of '{topic}' in simple terms for a student."
    elif action == "summarize":
        prompt = f"Summarize these notes in bullet points: {topic}"
    elif action == "quiz":
        prompt = f"Generate 3 simple MCQs on '{topic}' with answers."
    
   
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-8b:generateContent?key={API_KEY}"
    
    headers = {'Content-Type': 'application/json'}
    data = {"contents": [{"parts": [{"text": prompt}]}]}

    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response_json = response.json()
        
        if "candidates" in response_json:
            return response_json['candidates'][0]['content']['parts'][0]['text']
        else:
            
            error_msg = response_json.get('error', {}).get('message', 'Limit sampali aahe.')
            return f" Error: {error_msg}"
            
    except Exception as e:
        return f" Connection Error: {str(e)}"

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        action = request.form.get("action")
        user_input = request.form.get("user_input")
        if user_input:
            result = ai_study_helper(action, user_input)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)