import requests
import json

def pin_to_ipfs(data):
    assert isinstance(data,dict), f"Error pin_to_ipfs expects a dictionary"
    API_KEY = "63790f6027193e13b25d"
    PROJECT_SECRET = "380da3a8ca2c9413ed3f4899b918390582147c6221edca174994647892a9b3f7"
    url = "https://api.pinata.cloud/pinning/pinJSONToIPFS"

    # create headers as expected by pinata
    headers = {
        'Content-Type': 'application/json',
        "pinata_api_key": API_KEY,
        "pinata_secret_api_key": PROJECT_SECRET
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))
    response.raise_for_status()
    cid = response.json()['IpfsHash']

    return cid

def get_from_ipfs(cid,content_type="json"):
    assert isinstance(cid,str), f"get_from_ipfs accepts a cid in the form of a string"
    gateway = "https://ipfs.io/ipfs/"
    url = f"{gateway}{cid}"
    response = requests.get(url)
    response.raise_for_status()

    if content_type == "json":
        data = response.json()
    else:
        data = response.content

    assert isinstance(data, dict), f"get_from_ipfs expects a dictionary"

    return data

# if __name__ == "__main__":
#     sample_data = {
#         "name": "Alice",
#         "age": 30,
#         "city": "Wonderland"
#     }
#
#     cid = pin_to_ipfs(sample_data)
#     print(f"CID: {cid}")
#
#     retrieved_data = get_from_ipfs(cid)
#     print(f"Retrieved: {retrieved_data}")