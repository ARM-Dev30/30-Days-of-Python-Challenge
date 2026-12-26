"""
 * Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
 
 * Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
 
 * If a person skills has only JavaScript and React, print('He is a front end developer'), 
    if the person skills has Node, Python, MongoDB, print('He is a backend developer'), 
    if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), 
    else print('unknown title') - for more accurate results more conditions can be nested!
    
 * If the person is married and if he lives in Finland, print the information in the following format:
"""

person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}


def check_person_status(person):
    
    if "is_married" in person and "country" in person:
        if person["is_married"] and person["country"].lower() == "finland":
            print(f"{person['first_name']} {person['last_name']} lives in {person['country']}. He is married.")
    
    if 'skills' in person:
        print(f"Middle Skill: {person['skills'][len(person['skills'])//2]}")
        
        skill_limpias = [skill.lower() if isinstance(skill, str) else skill for skill in person['skills']]
        
        if 'python' in skill_limpias:
            print("We have python!")
            
        if len(person['skills']) == 2 and all(req in skill_limpias for req in ['javascript', 'react']):
            print('He is a front end developer')
        elif all(req in skill_limpias for req in ["react", "node", "mongodb"]):
            print('He is a fullstack developer')
        elif all(req in skill_limpias for req in ["node", "python", "mongodb"]):
            print('He is a backend developer')

        else:
            print('unknown title')
        
        

def main():
    check_person_status(person)

if __name__ == "__main__":
    main()
