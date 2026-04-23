from DB import insertRecord, getRecordForID, updateRecord

# ID for each question
# Type of response it needs
# Question text
QUESTIONS = {
    "required": [
        {"id": "adults", "type": "int", "question": "How many adults are in the household?"},
        {"id": "children", "type": "int", "question": "How many children are in the household?"},
        {
            "id": "pets",
            "type": "boolean",
            "question": "Are there any pets?",
            "follow-up": {
                "id": "dogs",
                "type": "boolean",
                "question": "Are there any dogs?"
            }
        },
        {
            "id": "medication",
            "type": "boolean",
            "question": "Is there anyone in the household taking critical medication?",
            
            "follow-up": {
                "id": "refrigeration",
                "type": "boolean",
                "question": "Does it require refrigeration?"
            }
        },
        {"id": "special_needs", "type": "boolean", "question": "Any special needs requiring evacuation assistance?"},
        {"id": "propane", "type": "boolean", "question": "Large propane tank (bigger than one for a grill?)"},
        {"id": "gas_connection", "type": "boolean", "question": "Natural gas connection?"},
        {"id": "address", "type": "required", "question": "What is the address?"}
    ],
    
    "optional": [
        {"id": "phone", "type": "other", "question": "Phone number?"},
        {"id": "email", "type": "other", "question": "Email?"},
        {"id": "medical_training", "type": "boolean", "question": "Does anyone have medical training?"},
        {"id": "neighbors", "type": "boolean", "question": "Does anyone in the household know the neighbors?"},
        {"id": "neighbors_key", "type": "boolean", "question": "Does anyone in the household have a neighbor's key?"},
        {"id": "newsletter", "type": "boolean", "question": "Want CERT newsletter?"},
        {"id": "use_contact", "type": "boolean", "question": "Allow contact use for non disaster related topics?"}
    ]
}


def checkFormat(type, answer, optional):
    """Checks if the format of the user's answer is correct

    Args:
        type (String): Type of answer required
        answer (String/int): Answer to current question
        optional (Boolean): If question is optional

    Returns:
        Boolean: If format is correct based on type of answer required
    """
    
    # If answer type is int
    if type == "int":
        if optional:
            return answer.isdigit() or answer == ""
        return answer.isdigit()

    # If answer type is yes or no
    elif type == "boolean":
        if optional:
            return answer.lower() in ["yes", "y", "no", "n"] or answer ==""
        return answer.lower() in ["yes", "y", "no", "n"]

    # If answer is only required and is not needed to answered in a certain way
    elif type == "required":
        return len(answer.strip()) > 0  # required text
    else:
        return True
        

def addNewRecord(edit, id):
    """Iterates through all the questions and stores the answers
        to insert into SQL Databas or edits record
        if new information is added
    """

    if edit:
        currentRecord = getRecordForID(id)
        
    answers = dict(currentRecord) if edit else {}
    
    # Required
    for q in QUESTIONS["required"]:
        correct = False
        
        while not correct:
            if edit:
                print(f"\nCurrent answer: {currentRecord[q['id']]}")

            answer = input(f"{q["question"]}: ")
            
            if edit:
                if answer == "":
                    answer = currentRecord[q["id"]]
                else:
                    print("\nEdited answer")
            
            print(f"Answer: {answer}")
            
            correct = checkFormat(q["type"], str(answer), False)

        # Cast type to int if needed
        if q["type"] == "int":
            answers[q["id"]] = int(answer)
        else:
            answers[q["id"]] = answer

        # Follow-up
        if "follow-up" in q:
            if str(answer).strip().lower() in ["yes", "y"]:
                follow = q["follow-up"]

                correct = False
                
                while not correct:
                    if edit:
                        print(f"\nCurrent answer: {currentRecord[follow['id']]}")
                    
                    followAnswer = input(f"{follow["question"]}: ")
                    
                    if edit:
                        if followAnswer == "":
                            followAnswer = currentRecord[follow["id"]]
                        else:
                            print("\nEdited answer")
                    
                    print(f"Answer: {followAnswer}")
                    
                    correct = checkFormat(follow["type"], str(followAnswer), False)

                # Cast type to int if needed
                if follow["type"] == "int":
                    answers[follow["id"]] = int(followAnswer)
                else:
                    answers[follow["id"]] = followAnswer
            else:
                answers[q["follow-up"]["id"]] = "no"

    # Optional
    for o in QUESTIONS["optional"]:
        correct = False
        
        while not correct:
            if edit:
                print(f"\nCurrent answer: {currentRecord[o['id']]}")
            
            answer = input(f"{o["question"]}: ")

            if answer == "":
                if edit:
                    answer = currentRecord[o['id']]
                else:
                    answer = ""
            
            print(f"\nAnswer: {answer}")

            # Validate
            if checkFormat(o["type"], str(answer), True):
                if o["type"] == "int":
                    answers[o["id"]] = int(answer)
                else:
                    answers[o["id"]] = answer
                break
            else:
                print("Invalid input. Try again.")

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

    if edit:
        updateRecord(id, data)
    else:
        insertRecord(data)