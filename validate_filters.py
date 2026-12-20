"""Independent CSV regression check; does not claim a live MongoDB test."""
import sys
import pandas as pd
from rescue_filters import rescue_query

frame = pd.read_csv(sys.argv[1])
for profile in ('reset', 'water', 'mountain', 'disaster'):
    query = rescue_query(profile)
    if not query:
        result = frame
    else:
        limits = query['age_upon_outcome_in_weeks']
        result = frame[(frame.animal_type == query['animal_type']) &
                       frame.breed.isin(query['breed']['$in']) &
                       (frame.sex_upon_outcome == query['sex_upon_outcome']) &
                       frame.age_upon_outcome_in_weeks.between(limits['$gte'], limits['$lte'])]
    print(f'{profile}: {len(result):,}')
