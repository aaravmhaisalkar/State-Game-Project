from flask import Flask, request, render_template, redirect, url_for, session
import country_game

app = Flask(__name__)

app.secret_key = "supersecretkey"


@app.route("/", methods=["GET"]) 
def base():
    session['points'] = 0
    session['total_questions'] = 0
    session['streak'] = 0
    session['last_5_states'] = []
    
    return render_template(
        'main.html',
        show_state=False
        )
    

@app.route("/get_state", methods=["POST","GET"]) 
def show_state():
    def get_state_function():
        if len(session['last_5_states']) > 5:
            session['last_5_states'].pop(0)
        
        print(session["last_5_states"])
        state_info = country_game.get_state()
        image = state_info[0]
        data = state_info[1]
        session["answer"] = data["state"]
        session["image"] = image
        

    get_state_function()
    while session["answer"][0] in session["last_5_states"]:
        get_state_function()
        
    return render_template(
        'main.html',
        source_image=session["image"],
        show_state = True
    )

@app.route("/check", methods=["POST"]) 
def check():
    response = request.form.get('state', type=str)
    response=response.strip()
    correct_answer = session.get('answer')
    if not correct_answer:
        return redirect(url_for("base"))

    if response.lower() == correct_answer.lower():
        message = f"Correct! You responded {response}"
        show_state = False
        session['points'] += 1
        session['streak'] += 1
        session['total_questions'] += 1
        session['last_5_states'].append(session["answer"][0])
    else:
        message = f"Wrong! You said {response}. It was {correct_answer}"
        show_state = False
        session['streak'] = 0
        session['total_questions'] += 1
        session['last_5_states'].append(session["answer"][0])
        
    return render_template(
        "main.html",
        show_state=show_state,
        value=message,
        points = session['points'],
        streak = session['streak'],
        total_questions = session['total_questions']
    )
    


if __name__ == "__main__": 
    app.run(debug=True) 