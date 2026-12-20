"""Client-approved rescue profiles, using exact dataset breed labels."""
PROFILES = {
    'water': (['Labrador Retriever Mix', 'Chesapeake Bay Retriever',
               'Newfoundland'], 'Intact Female', 26, 156),
    'mountain': (['German Shepherd', 'Alaskan Malamute',
                  'Old English Sheepdog', 'Siberian Husky', 'Rottweiler'],
                 'Intact Male', 26, 156),
    'disaster': (['Doberman Pinscher', 'German Shepherd', 'Golden Retriever',
                  'Bloodhound', 'Rottweiler'], 'Intact Male', 20, 300),
}


def rescue_query(profile):
    """Build a MongoDB query with both age limits in one field expression."""
    if profile == 'reset':
        return {}
    breeds, sex, minimum, maximum = PROFILES[profile]
    return {'animal_type': 'Dog', 'breed': {'$in': breeds},
            'sex_upon_outcome': sex,
            'age_upon_outcome_in_weeks': {'$gte': minimum, '$lte': maximum}}
