#!/usr/bin/env python3
import os
import sys
import json
import requests


userpass="userpass"
REPO = "KomodoPlatform"
BRANCH = "master"

SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
BASE_URL = f'https://raw.githubusercontent.com/{REPO}/developer-docs/{BRANCH}/docs/basic-docs/master/atomicdex'
API_DOCS_PATH = f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/master/atomicdex"

BRANCHES = ["master", "dev"]
API_FOLDERS = ["atomicdex-api-legacy", "atomicdex-api-20"]

IGNORE_FILES = ["rational_number_note.md"]

DOCS_FOLDERS = [
	f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/master/atomicdex/atomicdex-api-legacy",
	f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/master/atomicdex/atomicdex-api-20",
	f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/dev/atomicdex/atomicdex-api-legacy",
	f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/dev/atomicdex/atomicdex-api-20"
]

MM2_IP = 'http://127.0.0.1:7783'

def mm2_proxy(params):
  print(json.dumps(params))
  r = requests.post(MM2_IP, json.dumps(params))
  print(r.json())
  return r

def cleanup_json(json_bits):
	return json_bits.replace(
			'curl --location --request POST "http://127.0.0.1:7783" --header "Content-Type: application/json" --data-raw ', ''				 
			).replace(
			'curl --url "http://127.0.0.1:7783" --data ', ''				 
			).replace(
			'curl --url "http://127.0.0.1:7783" --data ', ''
			).replace(
			'""$userpass""', '"userpass"'
			).replace(
			"'$userpass'", "'userpass'"
			).replace(
			"$userpass", "userpass"
			).replace(
			"${userpass}", "userpass"			
			).replace(
			"logevents=1txindex=1addressindex=1", ""
			).replace(
			'"{', "{"
			).replace(
			'}"', "}"
			).replace(
			'"[', "["
			).replace(
			']"', "]"
			).replace(
			'lp_stats:395],', 'lp_stats:395]",'
			).replace(
			'utxo_common:449],', 'utxo_common:449]",'
			).replace(
			'utxo_common:1371],', 'utxo_common:1371]",'
			).replace(
			'eth:535],', 'eth:535]",'
			).replace(
			'lp_stats:124],', 'lp_stats:124]",'
			).replace(
			'lp_stats:121],', 'lp_stats:121]",'
			).replace(
			'lp_stats:374],', 'lp_stats:374]",'
			).replace(
			'maker_swap:1641],', 'maker_swap:1641]",'
			).replace(
			'maker_swap:1599],', 'maker_swap:1599]",'
			).replace(
			'utxo_common:301],', 'utxo_common:301]",'
			).replace(
			'lp_stats:374],', 'lp_stats:374]",'
			).replace(
			'\\"', '"'
			).replace(
			'"taker_swap:547] "taker_swap:543] timeout (180.0 > 180.0)""}', '"taker_swap:547] taker_swap:543] timeout (180.0 > 180.0)"}'
			).replace(
			'"lp_swap:1981] utxo:891] rpc_clients:738] JsonRpcError { request: JsonRpcRequest { jsonrpc: "2.0", id: "67", method: "blockchain.transaction.broadcast", params: [String("0400008085202f890182b342c114f806c5325f23f7e78dae5d186221ab502c86302c2c8082fa110f0a00000000d7473044022035791ea5548f87484065c9e1f0bdca9ebc699f2c7f51182c84f360102e32dc3d02200612ed53bca52d9c2568437f087598531534badf26229fe0f652ea72ddf03ca501201b8886b8a2cdb62505699400b694ac20f04d7bd4abd80e1ab154aa8d861fc093004c6b630420c1395db17521031bb83b58ec130e28e0a6d5d2acf2eb01b0d3f1670e021d47d31db8a858219da8ac6782012088a9143669eb83a007a3c507448d79f45a9f06ec2f36a888210326846707a52a233cfc49a61ef51b1698bbe6aa78fa8b8d411c02743c09688f0aac68ffffffff01460ec000000000001976a914444f0e1099709ba4d742454a7d98a5c9c162ceab88ac967e395d000000000000000000000000000000")]   }, error: Transport("rpc_clients:668] All electrums are currently disconnected") }',
			 '"Why does json do this to me?"'
			).replace(
			'"lp_swap:1981] utxo:891] rpc_clients:738] JsonRpcError { request: JsonRpcRequest { jsonrpc: "2.0", id: "67", method: "blockchain.transaction.broadcast", params: [String("0400008085202f890182b342c114f806c5325f23f7e78dae5d186221ab502c86302c2c8082fa110f0a00000000d7473044022035791ea5548f87484065c9e1f0bdca9ebc699f2c7f51182c84f360102e32dc3d02200612ed53bca52d9c2568437f087598531534badf26229fe0f652ea72ddf03ca501201b8886b8a2cdb62505699400b694ac20f04d7bd4abd80e1ab154aa8d861fc093004c6b630420c1395db17521031bb83b58ec130e28e0a6d5d2acf2eb01b0d3f1670e021d47d31db8a858219da8ac6782012088a9143669eb83a007a3c507448d79f45a9f06ec2f36a888210326846707a52a233cfc49a61ef51b1698bbe6aa78fa8b8d411c02743c09688f0aac68ffffffff01460ec000000000001976a914444f0e1099709ba4d742454a7d98a5c9c162ceab88ac967e395d000000000000000000000000000000")] }, error: Transport("rpc_clients:668] All electrums are currently disconnected") }',
			 '"Why does json do this to me?"'
			).replace(
			'"lp_swap:1888] eth:654] RPC error: Error { code: ServerError(-32010), message: "Transaction with the same hash was already imported.", data: None }',
			 '"Why does json do this to me?"'
			)
			# These last 4 are a mess. It'd be nice if the error response was cleaner.
			


files_lists = {}
methods_list = []
for branch in BRANCHES:
	for api_folder in API_FOLDERS:
		folder = f"{os.path.expanduser('~')}/GITHUB/KP/developer-docs/docs/basic-docs/{branch}/atomicdex/{api_folder}"

		files_lists.update({
			f"{branch}-{api_folder}": {}
		})

		methods = os.listdir(folder)

		for method in methods:
			if method.find(".md") > -1 and method not in IGNORE_FILES:
				methods_list.append(method.find(".md"))
				files_lists[f"{branch}-{api_folder}"].update({
					method.replace(".md", ""): {
						"commands": [],
						"responses": []
					}
				})

				reading = False
				reading_command = True
				with open(f"{folder}/{method}", "r") as f:
					# strip everything not within ```
					lines = f.readlines()
					json_bits = ''
					for line in lines:
						if '```' in line:
							if not reading:
								reading = True
							else:
								reading = False
						elif reading and line != '':
							if not line.startswith('"mm2"'):
								json_bits += line.strip()
			
					json_bits = cleanup_json(json_bits)

					i = 0
					if "}{" in json_bits:
						json_bits_list = json_bits.split("}{")
						for bit in json_bits_list:
								if i == 0:
									json_bits_list[i] = bit+"}"
								elif i == len(json_bits_list)-1:
									json_bits_list[i] = "{"+bit
								else:
									json_bits_list[i] = "{"+bit+"}"
								i += 1
					else:
						json_bits_list = [json_bits]

					
					i = 0
					j = 0
					sub_bits_list = []
					for bit in json_bits_list:
						if "][" in json_bits_list[i]:
							sub_bits_list = json_bits_list[i].split("][")
							for sub_bit in sub_bits_list:
								if j == 0:
									sub_bits_list[j] = sub_bit+"]"
								elif j == len(sub_bits_list)-1:
									sub_bits_list[j] = "["+sub_bit
								else:
									sub_bits_list[j] = "["+sub_bit+"]"
								j += 1

							json_bits_list[i] = None
						i += 1
					json_bits_list += sub_bits_list


					i = 0
					j = 0
					sub_bits_list = []
					for bit in json_bits_list:
						if json_bits_list[i]:
							if "]{" in json_bits_list[i]:
								sub_bits_list = json_bits_list[i].split("]{")
								for sub_bit in sub_bits_list:
									if j == 0:
											sub_bits_list[j] = sub_bit+"]"
									elif j == len(sub_bits_list)-1:
										sub_bits_list[j] = "{"+sub_bit
									else:
										sub_bits_list[j] = "{"+sub_bit+"}"
									j += 1

								json_bits_list[i] = None
						i += 1

					json_bits_list += sub_bits_list


					i = 0
					j = 0
					sub_bits_list = []
					for bit in json_bits_list:
						if json_bits_list[i]:
							if "}[" in json_bits_list[i]:
								sub_bits_list = json_bits_list[i].split("}[")

								for sub_bit in sub_bits_list:
									if j == 0:
										sub_bits_list[j] = sub_bit+"}"
									elif j == len(sub_bits_list)-1:
										sub_bits_list[j] = "["+sub_bit
									else:
										sub_bits_list[j] = "["+sub_bit+"]"
									j += 1

								json_bits_list[i] = None
						i += 1

					json_bits_list += sub_bits_list

					
				for bit in json_bits_list:
					if bit:
						try:
							if "future timed out" not in bit:
								x = json.loads(bit)
								if "method" in bit:
									files_lists[f"{branch}-{api_folder}"][method.replace(".md", "")]["commands"].append(x)
								else:
									files_lists[f"{branch}-{api_folder}"][method.replace(".md", "")]["responses"].append(x)

						except Exception as e:
							print("------------------------")
							print(json_bits_list)
							print(folder)
							print(method)
							print(e)
							print(bit)
							sys.exit()



# print(json.dumps(files_lists))
# print("Great Success!")
x = 0
y = 0

# Enable first
for branch_folder in files_lists:
	if 'batch_requests' in files_lists[branch_folder]:
		for i in range(len(files_lists[branch_folder]['batch_requests']["commands"])):
			command = files_lists[branch_folder]['batch_requests']["commands"][i]	
			mm2_proxy(command)
		

processed_methods = []
for branch_folder in files_lists:
	for method in files_lists[branch_folder]:

		if len(files_lists[branch_folder][method]["commands"]) == len(files_lists[branch_folder][method]["responses"]):
			x += 1
			for i in range(len(files_lists[branch_folder][method]["commands"])):
				command = files_lists[branch_folder][method]["commands"][i]	
				mm2_proxy(command)
				response = files_lists[branch_folder][method]["responses"][i]
			processed_methods.append(method)

		else:
			y += 1
			print(f"method '{method}' has {len(files_lists[branch_folder][method]['commands'])} commands and {len(files_lists[branch_folder][method]['responses'])} responses")
			#for i in range(len(files_lists[branch_folder][method]["commands"])):
				# print(f">>>>> {files_lists[branch_folder][method]['commands'][i]}")
			#for i in range(len(files_lists[branch_folder][method]["responses"])):
				# print(f"<<<<< {files_lists[branch_folder][method]['responses'][i]}")
			print()


print(f"{x} methods have matching responses")
print(f"{y} methods have mismatching responses")

sys.exit()
