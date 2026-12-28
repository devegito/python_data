def scouter_report(target, faction, **scan_details):
    scan = {
        'target_name' : target.title(),
        'faction_name' : faction.title(),
        **scan_details
    }

    return(scan)


frieza_scouter_report = scouter_report(
    'frieza',
    'galactic empire',
    power_level = '530000',
    form = 'Final Form',
    technique = 'Death Beam'
)

cell_scouter_report = scouter_report(
    'cell',
    'androids',
    power_level = '100000000',
    form = 'Perfect Form',
    technique = 'Kamehameha'
)

print(f"\n--- Frieza's Profile ---\n {frieza_scouter_report}")

print(f"\n--- Cell's Profile ---\n {cell_scouter_report}")