


from functools import wraps  # ---We use it to make the code easier to read  
import json




NOTES = {
  1: {"text": "Message No 1", "owner": "Andrew"},
  2: {"text": "Message No 2", "owner": "Alice"}
}

# here we must use [<note_id>]

def only_owner(func):
    @wraps(func)
    def wrapper(note_id, user_id):

        # check if the user is the owner of the note 
        if NOTES[note_id]["owner"] != user_id:   
            raise PermissionError("You are not the owner of this note") # IF the user user i not the owner of the note, it raises a "PermissionError"

        return func(note_id, user_id)
    return wrapper
# func <--- function that we are decorating 



  




def read_the_document(note_id, user_id):
    return NOTES[note_id]["text"]


read_the_document(1, "Andrew")  
