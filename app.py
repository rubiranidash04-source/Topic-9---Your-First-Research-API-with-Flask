from flask import Flask, request, jsonify

app = Flask(__name__)

def crew_research(topic):
    """Simple CrewAI-like research function"""
    summaries = {
        "Artificial Intelligence": "Artificial Intelligence is the simulation of human intelligence by machines.",
        "Python": "Python is a popular programming language used for web development, AI, and automation.",
        "Flask": "Flask is a lightweight Python framework used to build web applications and APIs."
    }

    return summaries.get(topic, f"{topic} is an important subject that can be researched further.")

@app.route('/research', methods=['POST'])
def research():
    data = request.get_json()

    if not data or 'topic' not in data:
        return jsonify({
            "success": False,
            "error": "Topic is required"
        }), 400

    topic = data['topic']
    result = crew_research(topic)

    return jsonify({
        "success": True,
        "result": result
    })

if __name__ == '__main__':
    app.run(debug=True)
