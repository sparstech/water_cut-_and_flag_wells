#write a program that Calculate water cut and flag wells with water cut > 60%
#without using pandas
#use appropriate units where need especially for the values in percentages
# Sample data creation for demonstration
wells_data = [
    {'well_id': 'Well_1', 'oil_production': 400, 'water_production': 600},
    {'well_id': 'Well_2', 'oil_production': 800, 'water_production': 200},
    {'well_id': 'Well_3', 'oil_production': 300, 'water_production': 700},
    {'well_id': 'Well_4', 'oil_production': 500, 'water_production': 500},
]
def calculate_water_cut_and_flag(wells):
    flagged_wells = []
    for well in wells:
        oil_production = well['oil_production']
        water_production = well['water_production']
        total_production = oil_production + water_production
        
        if total_production > 0:
            water_cut = (water_production / total_production) * 100  # Water cut in percentage
        else:
            water_cut = 0
        
        well['water_cut'] = water_cut
        
        if water_cut > 60:
            well['flagged'] = True
            flagged_wells.append(well)
        else:
            well['flagged'] = False
            
    return flagged_wells
flagged_wells = calculate_water_cut_and_flag(wells_data)
print("Flagged Wells with Water Cut > 60%:")
for well in flagged_wells:
    print(f"Well ID: {well['well_id']}, Water Cut: {well['water_cut']:.2f}%, Flagged: {well['flagged']}")# Output the results
    