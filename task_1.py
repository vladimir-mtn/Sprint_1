time_work = '1h 45m,360s,25m,30m 120s,2h 60s'

total_minutes = 0

time_values = time_work.split(',')

for time_part in time_values:
    elements = time_part.split()
    
    for element in elements:
        if 'h' in element:
            hours = int(element.replace('h', ''))
            total_minutes += hours * 60
            
        if 'm' in element:
            minutes = int(element.replace('m', ''))
            total_minutes += minutes
            
        if 's' in element:
            seconds = int(element.replace('s', ''))
            total_minutes += seconds // 60

print(total_minutes)