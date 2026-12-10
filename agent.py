NOTES = {
  1: {"text": "Message No 1", "owner": "Andrew"},
  2: {"text": "Message No 2", "owner": "Alice"}
}

# here we must use [<note_id>]


def read_the_document(note_id: int ) -> str:
    return NOTES[note_id]["text"]


read_the_document(1)
print(read_the_document(1))