import base64

encoded_string = '5yjR2GLcoGoij2ZK'
decoded_bytes = base64.b64decode(encoded_string)
decoded_string = decoded_bytes.decode('utf-8', 'ignore')
print(decoded_string)
