def register_fighter(applicant_list, confirmed_list):
    while applicant_list:
        processing_list = applicant_list.pop()
        print(f"\nMaster Roshi has verified fighter: {processing_list.title()}")
        confirmed_list.append(processing_list.title())

def display_tournament_bracket(confirmed_list):
    print("\n--- CONFIRMED FIGHTERS ---")
    for fighters in confirmed_list:
        print(f"- {fighters}")


applicant_queue = [
    'son goku',
    'prince vegeta',
    'saiyan broly',
    'jiren'
]

confirmed_roster = []

print("\n--- FIGHTERS QUEUE ---")

applicant_queue.reverse()

register_fighter(applicant_queue, confirmed_roster)

display_tournament_bracket(confirmed_roster)

print("\n--- REMAINING APPLICANTS ---")

print(f"{applicant_queue}")