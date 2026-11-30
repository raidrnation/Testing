import xmltodict
import json
import yaml

with open("router.xml", "r") as file:
    xml_reader = file.read()

router_dict = xmltodict.parse(xml_reader)
print(router_dict)

# router_dict = xmltodict.parse(xml_data)
# print(router_dict)
# for key, value in router_dict.items():
#     print(f"{key} {value}")

# with open("r1.json", "r") as file:
#     data = json.load(file)

# print(data)

router_json = '''
{
    "router": {
        "hostname": "R1",
        "interfaces": [
            {
                "id": "0",
                "enabled": "true",
                "name": "GigabitEthernet0/0",
                "ip": "192.168.1.254",
                "mask": "255.255.255.0"
            },
            {
                "id": "1",
                "enabled": "true",
                "name": "GigabitEthernet0/1",
                "ip": "172.16.1.2",
                "mask": "255.255.255.0"
            }
        ],
        "routing": {
            "routes": [
                {
                    "destination": "192.168.2.0",
                    "mask": "255.255.255.0",
                    "gateway": "192.168.1.253"
                },
                {
                    "destination": "0.0.0.0",
                    "mask": "0.0.0.0",
                    "gateway": "201.1.113.54"
                }
            ]
        }
    }
}
'''

data = json.loads(router_json)

with open("new_file.json", "w") as file:
    json.dump(router_json, file, indent=2)

with open("r1.yaml", "r") as file:
    data = yaml.safe_load(file)

print(data)





