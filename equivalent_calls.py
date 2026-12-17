def start_sim(warrior_name, mode='hyperbolic_chamber'):
    
    """Start a battle simulation with equivalent fuction call styles."""
    print(f"\n[SIMULATION]\nLoading training program for {warrior_name.title()}...")

    print(f"[MODE]\nActive Enviroment: {mode.replace('_', ' ')}.")

start_sim('goku')

start_sim(warrior_name='goku')

start_sim('vegeta', 'gravity_500x')

start_sim(warrior_name='vegeta', mode='gravity_500x')

start_sim(mode='gravity_500x', warrior_name='vegeta')