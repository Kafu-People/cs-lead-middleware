# (early prototype) naive downstream sink - just logged the contact.
# Replaced by salessmartly.push_contact with retries + dead-letter.
def push(contact):
    print("would push", contact)
    return {"id": "stub"}
