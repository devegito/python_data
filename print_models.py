import printing_functions as pf

unprinted_designs = [
    'scouter lens',
    'gravity dial',
    'senzu pouch',
    'radar body'

]

completed_models = []

unprinted_designs.reverse()

pf.print_models(unprinted_designs, completed_models)

pf.show_completed_models(completed_models)