lab_name =input( "enter name ")
if lab_name.lower()  == "adonia":
 print("welcome back," + lab_name)
else:
	 print ("Hello"+lab_name)
devices = ["router", "switch", "laptop"]
print(devices)
print(devices[0])
print(devices[1])
print(devices[-1])
devices.append("firewall")
print(devices)
for device in devices:
    if device == "firewall":
        print("Device:", device, "<- security device")
    else:
        print("Device:", device)
