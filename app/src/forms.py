from flask_wtf import FlaskForm
from wtforms import SelectField, BooleanField, SubmitField, EmailField, IntegerField
from wtforms.validators import DataRequired, ValidationError

import hashlib

class UserInfoForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()], 
                       render_kw={"class": "form-control", "placeholder": "Enter your email"})
    participant_number = IntegerField('Participant number',
                                      render_kw={"class":"form-control"})
    quiet_place = BooleanField('Are you in a quiet place?\n (Check to box below to confirm)', validators=[DataRequired()],
                               render_kw={"class": "form-control"})
    consent = BooleanField('By checking this checkbox, I confirm that:', validators=[DataRequired()],
                           render_kw={"class": "form-control"})
    submit = SubmitField('Continue', render_kw={"class": "btn"})

    def validate_participant_number(self, participant_number):
        hash_emails_2_keys = open("src/hashe2key", "r").read().splitlines()
        if not hashlib.sha256((self.email.data + str(self.participant_number.data)).encode()).hexdigest() in hash_emails_2_keys:
            raise ValidationError(f"Either the email or the participant number was incorrect. Please try again.")

class FeedbackForm(FlaskForm):
    personal = SelectField(
        'The system i had a conversation with felt personal (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    natural = SelectField(
        'The system i had a conversation with felt natural (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    real = SelectField(
        'The system if had a conversation with felt real (1 = strongly disagree | 5 strongly agree',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    enjoy = SelectField(
        'The system i had a conversation with made communication enjoyable (1 = strongly disagree | 5 strongly agree1)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    humanlike = SelectField(
        'The system i had a conversation with felt humanlike (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    sincere = SelectField(
        'The system i had a conversation with felt sincere (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    open = SelectField(
        'The system i had a conversation with felt open to dialogue (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    convo = SelectField(
        'The system i had a conversation with used a conversational style (1 = strongly disagree | 5 strongly agree',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    tone = SelectField(
        'The system i had a conversation with tried to communicate in a human tone (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    face = SelectField(
        'The system i had a conversation with felt like a face-to-face conversation (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    freq = SelectField(
        'I think that I would like to use this system frequently (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    comx = SelectField(
        'I found the system unnecessarily complex (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    ease = SelectField(
        'I thought the system was easy to use (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    tech = SelectField(
        'I think that I would need the support of a technical person to be able to use this system (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    funx = SelectField(
        'I found the various functions in this system were well integrated (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    inco = SelectField(
        'I thought there was too much inconsistency in this system (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    quic = SelectField(
        'I would imagine that most people would learn to use this system very quickly (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    cumb = SelectField(
        'I found the system very cumbersome to use (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    conf = SelectField(
        'I felt very confident using the system (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )
    learn = SelectField(
        'I needed to learn a lot of things before I could get going with this system (1 = strongly disagree | 5 strongly agree)',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        validators=[DataRequired()],
        render_kw={"class": "form-control"}
    )


    submit = SubmitField('Submit Feedback',
                         render_kw={"class": "btn"})