from DB import insertRecord, getRecordForID, updateRecord
from Questions import QUESTIONS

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