import os
from flask import Flask, render_template, request, redirect, url_for

# 1. Professional Path Configurations (To prevent TemplateNotFound errors)
# -----------------------------------------------------------------------
base_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__, 
            template_folder=os.path.join(base_dir, 'template'), # Ensure folder is named 'templates'
            static_folder=os.path.join(base_dir, 'static'))

# 2. Temporary Database (List of dictionaries)
# -----------------------------------------------------------------------
tasks = []

# 3. Application Routes
# -----------------------------------------------------------------------

@app.route('/')
def index():
    """Render the homepage and display the task list"""
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Add a new task with details from the form"""
    content = request.form.get('content')
    priority = request.form.get('priority')
    due_date = request.form.get('due_date')
    
    if content:
        # Create a simple ID based on list length
        task_id = len(tasks) 
        new_task = {
            'id': task_id,
            'content': content,
            'priority': priority,
            'date': due_date if due_date else "No Date",
            'completed': False
        }
        tasks.append(new_task)
    return redirect(url_for('index'))

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    """Toggle task status between completed and pending"""
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """Permanently delete a task from the list"""
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    return redirect(url_for('index'))

# 4. Run the Application
# -----------------------------------------------------------------------
if __name__ == '__main__':
    # Run in debug mode to see errors immediately during development
    app.run(debug=True)