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
