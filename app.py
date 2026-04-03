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

    #validate title is required
    if not data or 'title' not in data:
        abort(400, description="'title' field is required")
    
    todo = {
        'id': next_id,
        'title': data['title'],
        'done': False
        }

    todos.append(todo)
    next_id += 1

    return jsonify(todo), 201


#Fetch single todo by ID
@app.route('/todos/single/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    #searching for todo ny ID
    todo = next(
        (t for t in todos if t['id'] == todo_id), None
    )
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")

    return jsonify(todo), 200



#Update an exixting todo with ID
@app.route('/todos/update/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = next(
        (t for t in todos if t['id'] == todo_id), None
    )
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")

    data = request.get_json()
    if not data:
        abort(400, description="JSON body required")

    #update only the fields that were sent
    if 'title' in data:
        todo['title'] = data['title']
    if 'done' in data:
        todo['done'] = bool(data['done'])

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