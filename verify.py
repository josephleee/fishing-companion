with open('/Users/joseph/dev/joseph/fishing-app/fishing-app.html','r') as f:
    c = f.read()
print('HTML structure:')
for k in ['<html','</html>','<head','</head>','<body','</body>','<style','</style>']:
    n = c.count(k)
    print(f'  {k}: {n}')
print(f'Script: {c.count("<script")} open, {c.count("</script>")} close')
div_d = c.count('<div') - c.count('</div>')
print(f'Div balance: {div_d} (0=good)')
import re
species = re.findall(r"name:'([^']+)',seasons", c)
print(f'Species: {len(species)}')
print(f'Charts: {c.count("new Chart")}')
print(f'File OK: {len(c):,} bytes')
