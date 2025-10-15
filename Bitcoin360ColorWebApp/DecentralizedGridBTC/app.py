import os
from flask import Flask, render_template_string, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FloatField, BooleanField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

# --- 1. FLASK APPLICATION SETUP ---

# Use a memory-based SQLite database for simplicity in this single file.
# In a production app, you would use PostgreSQL or MySQL.
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///knowledge_base.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Secret key is mandatory for Flask-WTF forms and sessions
app.config['SECRET_KEY'] = 'your_super_secret_key_for_csrf_protection' 

db = SQLAlchemy(app)

# --- 2. DATA MODEL (Modeling Uncertainty) ---

class KnowledgeFact(db.Model):
    """
    Represents a piece of knowledge, explicitly tracking its certainty status.
    This is the core of "Knowing the Unknown Knowingly."
    """
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(200), default="Uncited")
    
    # Core fields for modeling uncertainty
    confidence_score = db.Column(db.Float, default=0.5) # 0.0 (Unknown) to 1.0 (Certain)
    known_gap = db.Column(db.Boolean, default=False)  # True if we know this fact is missing data
    investigation_priority = db.Column(db.Integer, default=1) # 1 (Low) to 5 (Urgent)

    def __repr__(self):
        return f"Fact('{self.title}', Confidence: {self.confidence_score}, Gap: {self.known_gap})"

# Initialize the database and create tables on first run
with app.app_context():
    db.create_all()
    # Add initial sample data if the table is empty
    if not KnowledgeFact.query.first():
        db.session.add(KnowledgeFact(
            title="Project Alpha Launch Date",
            content="The targeted launch date for Project Alpha is Q3 2026. This is based on preliminary projections.",
            source="Internal Memo V1.0",
            confidence_score=0.75,
            known_gap=False,
            investigation_priority=3
        ))
        db.session.add(KnowledgeFact(
            title="The History of the Azurian Empire",
            content="The primary political structure is unknown, but believed to be a decentralized council of Elders. Key historical texts describing the system are missing.",
            source="Primary Source Analysis",
            confidence_score=0.2,
            known_gap=True, # This is a KNOWN UNKNOWN
            investigation_priority=5 # High priority for research
        ))
        db.session.add(KnowledgeFact(
            title="Chemical Compound X Stability",
            content="Compound X is stable at room temperature. Testing at elevated temperatures is required.",
            source="Lab Experiment 4",
            confidence_score=1.0,
            known_gap=False,
            investigation_priority=1
        ))
        db.session.commit()


# --- 3. FORMS (Flask-WTF) ---

class FactForm(FlaskForm):
    """Form for adding and editing knowledge facts and their uncertainty metrics."""
    title = StringField('Fact Title', validators=[DataRequired()])
    content = TextAreaField('Content/Description', validators=[DataRequired()])
    source = StringField('Source Citation', validators=[DataRequired()])
    
    confidence_score = FloatField('Confidence Score (0.0 to 1.0)', 
                                  validators=[DataRequired(), NumberRange(min=0.0, max=1.0)], 
                                  default=0.7)
    
    known_gap = BooleanField('Is this a Known Gap/Missing Data (Known Unknown)?', 
                             default=False)
                             
    investigation_priority = IntegerField('Investigation Priority (1-5)', 
                                         validators=[DataRequired(), NumberRange(min=1, max=5)], 
                                         default=3)
    submit = SubmitField('Save Fact')


# --- 4. FLASK ROUTES ---

@app.route('/')
def dashboard():
    """
    Displays the main dashboard, calculating and visualizing the Known vs. Known Unknowns.
    """
    facts = KnowledgeFact.query.all()
    
    # Calculate core statistics for the "Knowingly Unknown" concept
    total_facts = len(facts)
    known_certain = sum(1 for fact in facts if fact.confidence_score >= 0.9 and not fact.known_gap)
    known_probable = sum(1 for fact in facts if 0.5 <= fact.confidence_score < 0.9 and not fact.known_gap)
    known_uncertain = sum(1 for fact in facts if fact.confidence_score < 0.5 and not fact.known_gap)
    known_unknown_gaps = sum(1 for fact in facts if fact.known_gap)
    
    # Calculate the total 'investigation score' of all known unknowns for prioritization
    total_gap_priority = sum(fact.investigation_priority for fact in facts if fact.known_gap)

    stats = {
        "Total Facts": total_facts,
        "Known Certain (Confidence > 0.9)": known_certain,
        "Known Probable (0.5 <= C < 0.9)": known_probable,
        "Known Uncertain (C < 0.5)": known_uncertain,
        "Known Unknown Gaps (Needs Research)": known_unknown_gaps,
        "Total Gap Urgency Score": total_gap_priority
    }

    # Sort facts by highest investigation priority first for the main list
    facts.sort(key=lambda x: x.investigation_priority, reverse=True)

    return render_template_string(DASHBOARD_TEMPLATE, facts=facts, stats=stats)


@app.route('/add', methods=['GET', 'POST'])
def add_fact():
    """Route to add a new knowledge fact."""
    form = FactForm()
    if form.validate_on_submit():
        new_fact = KnowledgeFact(
            title=form.title.data,
            content=form.content.data,
            source=form.source.data,
            confidence_score=form.confidence_score.data,
            known_gap=form.known_gap.data,
            investigation_priority=form.investigation_priority.data
        )
        db.session.add(new_fact)
        db.session.commit()
        return redirect(url_for('dashboard'))
        
    return render_template_string(FORM_TEMPLATE, form=form, title="Add New Fact")

@app.route('/fact/<int:fact_id>/update', methods=['GET', 'POST'])
def update_fact(fact_id):
    """Route to update an existing fact."""
    fact = db.session.get(KnowledgeFact, fact_id)
    if not fact:
        return redirect(url_for('dashboard'))

    form = FactForm(obj=fact) # Pre-populate form with existing fact data

    if form.validate_on_submit():
        fact.title = form.title.data
        fact.content = form.content.data
        fact.source = form.source.data
        fact.confidence_score = form.confidence_score.data
        fact.known_gap = form.known_gap.data
        fact.investigation_priority = form.investigation_priority.data
        
        db.session.commit()
        return redirect(url_for('dashboard'))

    return render_template_string(FORM_TEMPLATE, form=form, title=f"Update Fact: {fact.title}")


# --- 5. EMBEDDED HTML TEMPLATES ---

# Note: Using basic HTML/CSS for presentation since external files are not permitted.
# In a real Flask application, these would live in the 'templates' folder.

BASE_CSS = """
<style>
    body { font-family: 'Inter', sans-serif; background-color: #f4f7f9; color: #333; margin: 0; padding: 0; }
    .container { max-width: 1200px; margin: 40px auto; padding: 20px; background-color: #fff; border-radius: 12px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); }
    h1, h2, h3 { color: #1e3a8a; }
    .header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; border-bottom: 2px solid #e0e7ff; padding-bottom: 15px; }
    .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-bottom: 30px; }
    .stat-card { background-color: #e0f2fe; padding: 15px; border-radius: 8px; border-left: 5px solid #0ea5e9; }
    .stat-card.gap { background-color: #fee2e2; border-left: 5px solid #ef4444; }
    .stat-card p { margin: 0; font-size: 14px; color: #4b5563; }
    .stat-card strong { display: block; font-size: 24px; color: #1e3a8a; margin-top: 5px; }
    .fact-table { width: 100%; border-collapse: collapse; margin-top: 20px; }
    .fact-table th, .fact-table td { padding: 12px 15px; text-align: left; border-bottom: 1px solid #e5e7eb; }
    .fact-table th { background-color: #eff6ff; color: #1e3a8a; font-size: 14px; }
    .fact-table tr:hover { background-color: #f9fafb; }
    .fact-table .priority-5 { background-color: #fecaca; font-weight: bold; }
    .badge { padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; display: inline-block; }
    .badge.high { background-color: #dc2626; color: white; }
    .badge.medium { background-color: #fbbf24; color: #1f2937; }
    .badge.low { background-color: #10b981; color: white; }
    .badge.gap { background-color: #4b5563; color: white; }
    .btn { padding: 8px 15px; border-radius: 6px; text-decoration: none; font-weight: 600; cursor: pointer; transition: background-color 0.3s; margin-left: 10px; border: none; }
    .btn-primary { background-color: #1e3a8a; color: white; }
    .btn-primary:hover { background-color: #1e40af; }
    .btn-secondary { background-color: #f3f4f6; color: #1f2937; border: 1px solid #d1d5db; }
    .btn-secondary:hover { background-color: #e5e7eb; }
    form label { display: block; margin-top: 15px; font-weight: 600; color: #1e3a8a; }
    form input[type="text"], form input[type="number"], form textarea, form input[type="submit"] {
        width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box;
    }
    form textarea { min-height: 100px; }
    form .checkbox-group { display: flex; align-items: center; margin-top: 10px; }
    form .checkbox-group input { width: auto; margin-right: 10px; }
    .action-links a { margin-right: 10px; color: #2563eb; text-decoration: none; font-weight: 500;}
</style>
"""

DASHBOARD_TEMPLATE = BASE_CSS + """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Knowledge Explorer - Know the Unknown Knowingly</title>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Knowledge Uncertainty Dashboard</h1>
            <a href="{{ url_for('add_fact') }}" class="btn btn-primary">Add New Fact / Gap</a>
        </div>

        <h2>State of Knowledge: Explicitly Knowing the Unknown</h2>
        <div class="stats-grid">
            {% for key, value in stats.items() %}
            <div class="stat-card {% if 'Unknown' in key or 'Urgency' in key %}gap{% endif %}">
                <p>{{ key }}</p>
                <strong>{{ value | round(2) }}</strong>
            </div>
            {% endfor %}
        </div>

        <h2>Fact Register (Sorted by Investigation Priority)</h2>
        
        <table class="fact-table">
            <thead>
                <tr>
                    <th>Title</th>
                    <th>Source</th>
                    <th>Confidence</th>
                    <th>Status</th>
                    <th>Priority</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {% for fact in facts %}
                <tr class="{% if fact.investigation_priority >= 5 %}priority-5{% endif %}">
                    <td>{{ fact.title }}</td>
                    <td>{{ fact.source }}</td>
                    <td>
                        {{ fact.confidence_score | round(2) }}
                        {% if fact.confidence_score >= 0.9 %}
                            <span class="badge low">CERTAIN</span>
                        {% elif fact.confidence_score >= 0.5 %}
                            <span class="badge medium">PROBABLE</span>
                        {% else %}
                            <span class="badge high">UNCERTAIN</span>
                        {% endif %}
                    </td>
                    <td>
                        {% if fact.known_gap %}
                            <span class="badge gap">KNOWN UNKNOWN</span>
                        {% else %}
                            <span class="badge low">KNOWN FACT</span>
                        {% endif %}
                    </td>
                    <td>
                        {{ fact.investigation_priority }}
                        {% if fact.investigation_priority >= 4 %}
                            <span class="badge high">URGENT</span>
                        {% endif %}
                    </td>
                    <td class="action-links">
                        <a href="{{ url_for('update_fact', fact_id=fact.id) }}">Edit/Update</a>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>

    </div>
</body>
</html>
"""

FORM_TEMPLATE = BASE_CSS + """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{ title }}</h1>
            <a href="{{ url_for('dashboard') }}" class="btn btn-secondary">← Back to Dashboard</a>
        </div>

        <form method="POST">
            {{ form.hidden_tag() }}
            
            {{ form.title.label }}
            {{ form.title(class="form-control") }}
            {% for error in form.title.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}

            {{ form.content.label }}
            {{ form.content(class="form-control") }}
            {% for error in form.content.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}

            {{ form.source.label }}
            {{ form.source(class="form-control") }}
            {% for error in form.source.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}

            <h2>Uncertainty Modeling (Knowing the Unknown)</h2>

            {{ form.confidence_score.label }}
            {{ form.confidence_score(class="form-control") }}
            <p style="font-size: 12px; color: #6b7280;">Score of 1.0 is absolute certainty. 0.0 is complete conjecture/unknown.</p>
            {% for error in form.confidence_score.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
            
            <div class="checkbox-group">
                {{ form.known_gap() }}
                {{ form.known_gap.label }}
            </div>
            <p style="font-size: 12px; color: #6b7280;">Check this if you are recording a piece of missing data or a known limitation in the knowledge set (a 'Known Unknown').</p>


            {{ form.investigation_priority.label }}
            {{ form.investigation_priority(class="form-control") }}
            <p style="font-size: 12px; color: #6b7280;">Set urgency for researching this fact/gap (1=Low, 5=Urgent).</p>
            {% for error in form.investigation_priority.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
            
            {{ form.submit(class="btn btn-primary", style="margin-top: 25px; width: 100%;") }}
        </form>

    </div>
</body>
</html>
"""

# --- 6. RUN THE APPLICATION ---

if __name__ == '__main__':
    # Setting host='0.0.0.0' makes it accessible externally if needed, 
    # but 127.0.0.1:5000 is usually sufficient for local dev.
    app.run(debug=True)
