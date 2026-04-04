from curses import error

from utils.validators import validate_payload, validate_required_fields, validate_field_length, validate_email, validate_task_description, validate_phone, validate_unique_field, positive_integer

from flask import Flask , jsonify, request, abort

app = Flask(__name__)

#In-memory storage - a list of dictionaries
todos = [
        #{'id': 1, 'title': "Buy groceries", 'done': False }
    ]
next_id = 1        #auto-increamenting ID counter


#app.py - add below your data store
@app.route('/todos/all', methods=['GET'])
def get_todos():
    return jsonify(todos) , 200


#create a new todo
@app.route('/todos/create', methods=['POST'])
def create_todo():
    global next_id
    data = request.get_json()

    #validate the payload exixts ans is a proper JSON
    payload = validate_payload(data)
    if payload:
        return ({"error": payload}, 400)
    
    
    
    #validate required fields
    # return data
    if not data or 'task_description' not in data:
        abort(400, description="'task_description' field is required")
    if not data or 'first_name' not in data:
        abort(400, description="'first_name' field is required")
    if not data or 'last_name' not in data:
        abort(400, description="'last_name' field is required")
    if not data or 'email' not in data:
        abort(400, description="'email' field is required")
    if not data or 'phone' not in data:
        abort(400, description="'phone' field is required")

    error = (validate_required_fields(data, 'task_description') or
        validate_required_fields(data, 'first_name') or
        validate_required_fields(data, 'last_name') or
        validate_required_fields(data, 'email') or
        validate_required_fields(data, 'phone')or
        validate_field_length(data, 'first_name') or
        validate_field_length(data, 'last_name'))
    if error:
        return {error}, 400
    # validate task_description
    if validate_task_description(data['task_description']):
        return { "error": "Task description must be at least 10 characters long" }, 400


    # return data
    # # Email format validation
    if not validate_email(data['email']):
        return { "error": "Invalid email format" }, 400

    # # Phone validation
    if not validate_phone(data['phone']):
        return { "error": "Phone number must be numeric and at least 11 digits long starting with a valid prefix (070, 080, 090, 081, 091)" }, 400
    
    # # Check for duplicate email
    if not validate_unique_field(todos, 'email', data['email']):
        return { "error": f"User with email '{data['email']}' already exists" }, 400
    
    # # Check for duplicate phone number
    if not validate_unique_field(todos, 'phone', data['phone']):
        return { "error": f"User with phone number '{data['phone']}' already exists" }, 400
    
    
    todo = {
        'id': next_id,
        'task_description': data['task_description'],
        'first_name': data['first_name'],
        'last_name': data['last_name'],
        'email': data['email'],
        'phone': data['phone'],
        'status': data.get('status', 'pending')
        }

    todos.append(todo)
    next_id += 1

    return todo, 201


#Fetch single todo by ID
@app.route('/todos/single/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    #searching for todo by ID
    todo = next(
        (t for t in todos if t['id'] == todo_id), None
    )
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")

    return jsonify(todo), 200



#Update an exixting todo with ID
@app.route('/todos/update/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    todo = next(
        (t for t in todos if t['id'] == todo_id), None
    )
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")


        data = request.get_json()
        if not data:
            abort(400, description="JSON body required")

    #update only the fields that were sent
        if 'task_description' in data:
            todo['task_description'] = data['task_description']
        if 'first_name' in data:
            todo['first_name'] = data['first_name']
        if 'last_name' in data:
            todo['last_name'] = data['last_name']
        if 'email' in data:
            todo['email'] = data['email']
        if 'phone' in data:
            todo['phone'] = data['phone']
        if 'status' in data:
            todo['status'] = bool(data['status'])

    return jsonify(todo), 200


#delete an existing todo with ID
@app.route('/todos/delete/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todo = next(
        (t for t in todos if t['id'] == todo_id), None
    )
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")

    todos.remove(todo)
    return '' , 204      #204  =  No content





@app.errorhandler(400)
@app.errorhandler(404)
def handler_error(error):
    return jsonify({'error': str(error)}), error.code


#run the app
if __name__=='__main__':
    app.run(debug=True)