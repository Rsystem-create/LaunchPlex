import mido

keywords = ['Launchpad', 'Mini', 'MK3']

ports = mido.get_output_names()

for port in ports:
    if all(keyword in port for keyword in keywords):
        inport = mido.open_input(port)
        print(f"Opened input port: {port}")
        break