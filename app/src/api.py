from flask import render_template, request, redirect, url_for, flash, session, jsonify
from src import app
from src.forms import UserInfoForm, FeedbackForm
from src.dialog_manager.dialog import DialogManager
import pandas as pd
import hashlib
import os
import uuid

dialog_manager_instances = {}

@app.before_request
def ensure_session_id():
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())  # Generate a unique session ID

def get_session_id():
    return session['session_id']

def get_dialog_manager():
    session_id = get_session_id()
    if session_id not in dialog_manager_instances:
        dialog_manager_instances[session_id] = DialogManager()
    return dialog_manager_instances[session_id]

@app.route('/', methods=['GET', 'POST'])
def index():
    form = UserInfoForm()
    if form.validate_on_submit():
        session['email_hash'] = hashlib.sha256(form.email.data.encode()).hexdigest()
        session['iteration'] = 1
        session['dialogue_complete'] = False  
        session['exchange_count'] = 0  
        session['participant_number'] = form.participant_number.data

        quiet_place = form.quiet_place.data
        consent = form.consent.data

        df_ = pd.DataFrame({
            'email': [session['email_hash']],
            'participant_number': [session['participant_number']],
            'quiet_place': [quiet_place],
            'consent': [consent],
            'personal1': [""],
            'natural1': [""],
            'real1': [""],
            'enjoy1': [""],
            'humanlike1': [""],
            'sincere1': [""],
            'open1': [""],
            'convo1': [""],
            'tone1': [""],
            'face1': [""],
            'freq1': [""],
            'comx1': [""],
            'ease1': [""],
            'tech1': [""],
            'funx1': [""],
            'inco1': [""],
            'quic1': [""],
            'cumb1': [""],
            'conf1': [""],
            'learn1': [""],
            'personal2': [""],
            'natural2': [""],
            'real2': [""],
            'enjoy2': [""],
            'humanlike2': [""],
            'sincere2': [""],
            'open2': [""],
            'convo2': [""],
            'tone2': [""],
            'face2': [""],
            'freq2': [""],
            'comx2': [""],
            'ease2': [""],
            'tech2': [""],
            'funx2': [""],
            'inco2': [""],
            'quic2': [""],
            'cumb2': [""],
            'conf2': [""],
            'learn2': [""],
            'personal3': [""],
            'natural3': [""],
            'real3': [""],
            'enjoy3': [""],
            'humanlike3': [""],
            'sincere3': [""],
            'open3': [""],
            'convo3': [""],
            'tone3': [""],
            'face3': [""],
            'freq3': [""],
            'comx3': [""],
            'ease3': [""],
            'tech3': [""],
            'funx3': [""],
            'inco3': [""],
            'quic3': [""],
            'cumb3': [""],
            'conf3': [""],
            'learn3': [""],
            'personal4': [""],
            'natural4': [""],
            'real4': [""],
            'enjoy4': [""],
            'humanlike4': [""],
            'sincere4': [""],
            'open4': [""],
            'convo4': [""],
            'tone4': [""],
            'face4': [""],
            'freq4': [""],
            'comx4': [""],
            'ease4': [""],
            'tech4': [""],
            'funx4': [""],
            'inco4': [""],
            'quic4': [""],
            'cumb4': [""],
            'conf4': [""],
            'learn4': [""],
        })
        
        if os.path.exists('/data/data.csv') and os.path.getsize('/data/data.csv') > 0:
            df = pd.read_csv('/data/data.csv')
            df_cc = pd.concat([df, df_], ignore_index=True)
        else:
            df_cc = df_

        df_cc.to_csv('/data/data.csv', index=False)
        return redirect(url_for("welcome"))
    return render_template('index.html', form=form)

@app.route('/welcome')
def welcome():
    return render_template('welcome.html')

@app.route('/dialogue', methods=['GET', 'POST'])
def dialogue():
    feedback_form = FeedbackForm()
    dm = get_dialog_manager()
    
    # Check if the dialogue has been completed
    if session.get('dialogue_complete', False):
        app.logger.info([session.get('dialogue_complete', False),
                         session.get('iteration', 1)])
        if feedback_form.validate_on_submit():
            # Process the feedback submission
            personal = feedback_form.personal.data
            natural = feedback_form.natural.data
            real = feedback_form.real.data
            enjoy = feedback_form.enjoy.data
            humanlike = feedback_form.humanlike.data
            sincere = feedback_form.sincere.data
            open = feedback_form.open.data
            convo = feedback_form.convo.data
            tone = feedback_form.tone.data
            face = feedback_form.face.data
            freq = feedback_form.freq.data
            comx = feedback_form.comx.data
            ease = feedback_form.ease.data
            tech = feedback_form.tech.data
            funx = feedback_form.funx.data
            inco = feedback_form.inco.data
            quic = feedback_form.quic.data
            cumb = feedback_form.cumb.data
            conf = feedback_form.conf.data
            learn = feedback_form.learn.data

            df = pd.read_csv('/data/data.csv')
            index = df[df['email'] == session.get('email_hash')].index
            df.loc[index[0], f"personal{session.get('iteration')}"] = personal
            df.loc[index[0], f"natural{session.get('iteration')}"] = natural
            df.loc[index[0], f"real{session.get('iteration')}"] = real
            df.loc[index[0], f"enjoy{session.get('iteration')}"] = enjoy
            df.loc[index[0], f"humanlike{session.get('iteration')}"] = humanlike
            df.loc[index[0], f"sincere{session.get('iteration')}"] = sincere
            df.loc[index[0], f"open{session.get('iteration')}"] = open
            df.loc[index[0], f"convo{session.get('iteration')}"] = convo
            df.loc[index[0], f"tone{session.get('iteration')}"] = tone
            df.loc[index[0], f"face{session.get('iteration')}"] = face
            df.loc[index[0], f"freq{session.get('iteration')}"] = freq
            df.loc[index[0], f"comx{session.get('iteration')}"] = comx
            df.loc[index[0], f"ease{session.get('iteration')}"] = ease
            df.loc[index[0], f"tech{session.get('iteration')}"] = tech
            df.loc[index[0], f"funx{session.get('iteration')}"] = funx
            df.loc[index[0], f"inco{session.get('iteration')}"] = inco
            df.loc[index[0], f"quic{session.get('iteration')}"] = quic
            df.loc[index[0], f"cumb{session.get('iteration')}"] = cumb
            df.loc[index[0], f"conf{session.get('iteration')}"] = conf
            df.loc[index[0], f"learn{session.get('iteration')}"] = learn
            df.to_csv('/data/data.csv', index=False)

            iteration = session.get('iteration', 1)
            if iteration < 4:
                dm._reset()
                session['iteration'] = iteration + 1
                app.logger.info(f"iteration: {iteration}")
                session['dialogue_complete'] = False  
                session['exchange_count'] = 0  
                return redirect(url_for('dialogue'))  
            else:
                return redirect(url_for('thank_you'))

        return render_template('dialogue.html', iteration=session.get('iteration', 1), feedback_form=feedback_form)

    # If the dialogue is ongoing
    if request.method == 'POST':
        user_message = request.json.get('message')
        response = handle_dialogue(user_message)

        if response['dialogue_complete']:
            return jsonify({'response': response['response'], 'dialogue_complete': session['dialogue_complete'], 'iteration': session.get('iteration', 1)})

        return jsonify({'response': response['response'], 'participant_number': response['participant_number'], 'iteration': session.get('iteration', 1)})

    return render_template('dialogue.html', iteration=session.get('iteration', 1), feedback_form=feedback_form)


@app.route('/handle_dialogue', methods=['POST'])
def handle_dialogue():
    user_message = request.json.get('message')
    dm = get_dialog_manager()

    if session.get('exchange_count') == 0:
        session['exchange_count'] = 1
        response = dm.run() 
    else:
        session['exchange_count'] += 1 
        response = dm.run(user_utterance=user_message) 

    exit_keywords = ['bye', 'goodbye', 'thank you', 'thanks']
    if any(keyword in user_message.lower() for keyword in exit_keywords):
        session['dialogue_complete'] = True
        return jsonify({'response': "Thank you for the conversation! Goodbye!", 'dialogue_complete': session['dialogue_complete'], 'iteration': session.get('iteration', 1)})

    return jsonify({'response': response, 'dialogue_complete': session['dialogue_complete'], 'participant_number': session['participant_number'], 'iteration': session.get('iteration', 1)})


@app.route('/thank_you')
def thank_you():
    return render_template('thank_you.html')

if __name__ == '__main__':
    app.run(debug=True)
