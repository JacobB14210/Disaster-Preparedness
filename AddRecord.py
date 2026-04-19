from DB import insertRecord

# TODO: Add type to each question?
QUESTIONS = {
    "required": [
        {"id": "adults", "question": "How many adults are in the household?"},
        {"id": "children", "question": "How many children are in the household?"},
        {
            "id": "pets",
            "question": "Are there any pets?",
            "follow-up": {
                "id": "dogs",
                "question": "Are there any dogs?"
            }
        },
        {
            "id": "medication",
            "question": "Is there anyone in the household taking critical medication?",
            "follow-up": {
                "id": "refrigeration",
                "question": "Does it require refrigeration?"
            }
        },
        {"id": "special_needs", "question": "Any special needs requiring evacuation assistance?"},
        {"id": "propane", "question": "Large propane tank (bigger than one for a grill?)"},
        {"id": "gas_connection", "question": "Natural gas connection?"},
        {"id": "address", "question": "What is the address?"}
    ],
    
    "optional": [
        {"id": "phone", "question": "Phone number?"},
        {"id": "email", "question": "Email?"},
        {"id": "medical_training", "question": "Does anyone have medical training?"},
        {"id": "neighbors", "question": "Does anyone in the household know the neighbors?"},
        {"id": "neighbors_key", "question": "Does anyone in the household have a neighbor's key?"},
        {"id": "newsletter", "question": "Want CERT newsletter?"},
        {"id": "use_contact", "question": "Allow contact use for non disaster related topics?"}
    ]
}


def checkFormat(id, answer):
    if id in ["adults", "children"]:
        return answer.isdigit()

    elif id in ["pets", "medication", "special_needs", "propane", "gas_connection"]:
        return answer.lower() in ["yes", "y", "no", "n"]

    # TODO: Do I need this?
    elif id == "address":
        return len(answer.strip()) > 0  # required text

    else:
        return True 
        

def addNewRecord():
    answers = {}

    # Required
    for q in QUESTIONS["required"]:
        correct = False
        
        while not correct:
            answer = input(q["question"] + "\n")
            correct = checkFormat(q["id"], answer)

        # assign AFTER validation
        if q["id"] in ["adults", "children"]:
            answers[q["id"]] = int(answer)
        else:
            answers[q["id"]] = answer

        # Follow-up
    if "follow-up" in q:
        if answer.lower() in ["yes", "y"]:
            follow = q["follow-up"]

            correct = False
            while not correct:
                followAnswer = input(follow["question"] + "\n")
                correct = checkFormat(follow["id"], followAnswer)

            answers[follow["id"]] = followAnswer
        else:
            answers[q["follow-up"]["id"]] = ""

    # Optional
    for o in QUESTIONS["optional"]:
        correct = False
        
        while not correct:
            answer = input(o["question"] + "\n")

            if answer == "":
                answers[o["id"]] = ""
                break  # allow skipping optional

            correct = checkFormat(o["id"], answer)

        answers[o["id"]] = answer

    # Convert dict to tuple
    data = (
        answers.get("adults"),
        answers.get("children"),
        answers.get("pets"),
        answers.get("dogs"),
        answers.get("medication"),
        answers.get("refrigeration"),
        answers.get("special_needs"),
        answers.get("propane"),
        answers.get("gas_connection"),
        answers.get("address"),
        answers.get("phone"),
        answers.get("email"),
        answers.get("medical_training"),
        answers.get("neighbors"),
        answers.get("neighbors_key"),
        answers.get("newsletter"),
        answers.get("use_contact")
    )

    insertRecord(data)